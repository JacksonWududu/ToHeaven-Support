"""Precompile the app's Rime data with the already-vendored macOS static library."""

import hashlib
import json
import pathlib
import shutil
import subprocess
import tempfile


ROOT = pathlib.Path(__file__).resolve().parents[1]
RIME = ROOT / "ThirdParty/Rime"
RESOURCES = ROOT / "Resources/Keyboard/Rime"
SCHEMAS = ("toheaven_pinyin", "toheaven_zhuyin", "toheaven_quick")
DICTIONARIES = ("pinyin_simp", "toheaven_zhuyin", "terra_pinyin",
                "toheaven_quick", "cangjie5_special", "quick5.supplement")
CHECKS = (("toheaven_pinyin", "tianqi", "天气"),
          ("toheaven_zhuyin", "su3", "你"),
          ("toheaven_zhuyin", "wu0 fu4", "天氣"),
          ("toheaven_quick", "ab", "明"),
          ("toheaven_quick", "of", "你"))

HELPER = r"""
#include <stdio.h>
#include <string.h>
#include "RimeShim.h"

int main(int argc, char **argv) {
    if (argc != 9) return 2;
    RimeApi_stdbool *api = rime_get_api_stdbool();
    if (!api || !RIME_API_AVAILABLE(api, setup) ||
        !RIME_API_AVAILABLE(api, deployer_initialize) ||
        !RIME_API_AVAILABLE(api, deploy_schema)) return 3;
    RIME_STRUCT(RimeTraits, traits);
    const char *modules[] = {"core", "dict", "gears", "levers", NULL};
    traits.shared_data_dir = argv[2];
    traits.user_data_dir = argv[3];
    traits.prebuilt_data_dir = argv[4];
    traits.staging_dir = argv[4];
    traits.modules = modules;
    traits.app_name = "rime.toheaven_resource_builder";
    traits.log_dir = "";
    traits.min_log_level = 2;
    api->setup(&traits);
    if (strcmp(argv[1], "deploy") == 0) {
        api->deployer_initialize(&traits);
        Bool ok = api->deploy_config_file("default.yaml", "config_version") &&
                  api->deploy_schema(argv[5]);
        api->finalize();
        return ok ? 0 : 4;
    }
    // No maintenance/deployment call is made while validating read-only resources.
    api->initialize(&traits);
    RimeSessionId session = api->create_session();
    if (!session || !api->select_schema(session, argv[6])) return 5;
    const char *keys = argv[7];
    while (*keys) api->process_key(session, *keys++, 0);
    RIME_STRUCT(RimeContext_stdbool, context);
    Bool found = false;
    if (api->get_context(session, &context)) {
        for (int i = 0; i < context.menu.num_candidates; ++i) {
            if (strcmp(context.menu.candidates[i].text, argv[8]) == 0) found = true;
        }
        if (!found) {
            fprintf(stderr, "Raw input: %s; preedit: %s; candidates:",
                    api->get_input(session), context.composition.preedit);
            for (int i = 0; i < context.menu.num_candidates; ++i)
                fprintf(stderr, " [%s]", context.menu.candidates[i].text);
            fprintf(stderr, "\n");
        }
        api->free_context(&context);
    }
    api->clear_composition(session);
    api->destroy_session(session);
    api->finalize();
    if (!found) fprintf(stderr, "Read-only %s did not offer %s for %s.\n", argv[6], argv[8], argv[7]);
    return found ? 0 : 6;
}
"""


def build():
    include = RIME / "include"
    library = RIME / "librime-static.xcframework/macos-arm64_x86_64/librime.a"
    dictionaries = [RIME / "source_data" / f"{name}.dict.yaml" for name in DICTIONARIES]
    configurations = [RESOURCES / "default.yaml"] + [RESOURCES / f"{name}.schema.yaml" for name in SCHEMAS]
    data = dictionaries + [RIME / "source_data/zhuyin.yaml", RIME / "source_data/essay.txt"] + configurations
    inputs = [include / "RimeShim.h", library] + data
    for path in inputs:
        if not path.is_file():
            raise FileNotFoundError(path)

    temporary = pathlib.Path(tempfile.mkdtemp(prefix="toheaven-rime-build-")).resolve()
    print(f"Created temporary directory: {temporary}", flush=True)
    try:
        source, user, generated = (temporary / name for name in ("shared", "user", "build"))
        for directory in (source, user, generated):
            directory.mkdir()
        for path in data:
            shutil.copy2(path, source / path.name)
        helper_source = temporary / "deploy.c"
        helper_source.write_text(HELPER, encoding="utf-8")
        helper = temporary / "deploy"
        subprocess.run(["xcrun", "clang", "-std=c11", "-I", str(include),
                        str(helper_source), str(library), "-lc++", "-o", str(helper)], check=True)
        for schema in SCHEMAS:
            subprocess.run([str(helper), "deploy", str(source), str(user), str(generated),
                            str(source / f"{schema}.schema.yaml"), schema, "", ""], check=True)

        artifacts = sorted(path for path in generated.iterdir()
                           if path.is_file() and path.suffix in (".bin", ".yaml"))
        names = {path.name for path in artifacts}
        required = {"default.yaml"}
        for schema, dictionary in zip(SCHEMAS, ("pinyin_simp", "toheaven_zhuyin", "toheaven_quick")):
            prism = dictionary if schema == "toheaven_pinyin" else schema
            required.update((f"{schema}.schema.yaml", f"{dictionary}.table.bin",
                             f"{dictionary}.reverse.bin", f"{prism}.prism.bin"))
        if not required.issubset(names):
            raise RuntimeError(f"Incomplete Rime prebuild: {sorted(names)}")

        runtime = temporary / "readonly-runtime"
        runtime.mkdir()
        shutil.copytree(generated, runtime / "build")
        shutil.copytree(RESOURCES / "opencc", runtime / "opencc")
        for path in configurations:
            shutil.copy2(path, runtime / path.name)
        # Check exactly the published files; exclude deployment bookkeeping.
        for path in (runtime / "build").iterdir():
            if path.name not in names:
                path.unlink()
        runtime_paths = [runtime] + list(runtime.rglob("*"))
        for path in runtime_paths:
            path.chmod(0o555 if path.is_dir() else 0o444)
        try:
            for schema, keys, expected in CHECKS:
                subprocess.run([str(helper), "check", str(runtime), str(user),
                                str(runtime / "build"), "unused", schema, keys, expected], check=True)
        finally:
            for path in runtime_paths:
                path.chmod(0o755 if path.is_dir() else 0o644)

        output = RESOURCES / "build"
        output.mkdir(exist_ok=True)
        checksums = {}
        for path in artifacts:
            shutil.copy2(path, output / path.name)
            checksum = hashlib.sha256(path.read_bytes()).hexdigest()
            checksums[path.name] = {"bytes": path.stat().st_size, "sha256": checksum}
            print(f"{path.name}: {path.stat().st_size:,} bytes; SHA-256 {checksum}")
        (RIME / "precompiled-data.json").write_text(
            json.dumps({"schemas": SCHEMAS, "files": checksums}, indent=2) + "\n",
            encoding="utf-8")
        print(f"Total: {sum(path.stat().st_size for path in artifacts):,} bytes")
        print("Verified read-only runtime lookup without deploying or writing user frequencies to the bundle.")
    finally:
        # This exact directory was created above for this invocation only.
        shutil.rmtree(temporary)
        print(f"Removed temporary directory: {temporary}", flush=True)


if __name__ == "__main__":
    build()
