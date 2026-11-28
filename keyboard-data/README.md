# Dearward — Keyboard Data Corresponding Source & Open Source Notices

This directory publishes the corresponding source files, derived Rime schemas, wrapper dictionaries, build script, and third-party license notices for the offline typewriter keyboard bundled in **Dearward**.

It contains **only** open-source keyboard data, derived YAML schemas/dictionaries, build scripts, and license texts. The application's proprietary Swift, UI, rendering, audio, and artwork code is not included here.

本目录公开 **Dearward** 内置复古打字机键盘所使用离线词库与输入方案的对应源数据、派生配置文件、构库脚本及完整第三方许可证与声明，不包含 App 自身的专有业务代码与美术资源。

---

## Contents

| Path | Purpose |
| --- | --- |
| `Resources/Keyboard/Rime/*.yaml` | App-derived Rime schemas (`default.yaml`, `toheaven_pinyin.schema.yaml`, `toheaven_zhuyin.schema.yaml`, `toheaven_quick.schema.yaml`) |
| `Resources/Keyboard/Rime/opencc/` | OpenCC 1.1.9 `s2t` conversion data (`s2t.json`, `STCharacters.ocd2`, `STPhrases.ocd2`) and `copyright` |
| `Resources/Keyboard/Rime/licenses/` | Full license texts (`GPL-3.0.txt`, LGPL-3.0 `rime-*.LICENSE`, MIT `cangjie5-mit.LICENSE`, Apache-2.0, BSD-3-Clause), `AUTHORS`, `DATA_NOTICES.md`, `THIRD_PARTY_NOTICES.md`, and statically linked C++ dependency notices (`third-party-notices/`) |
| `ThirdParty/Rime/source_data/` | Pinned upstream Rime dictionary & algebra inputs (`pinyin_simp.dict.yaml`, `zhuyin.yaml`, `terra_pinyin.dict.yaml`, `Cangjie5_special.txt`, `cangjie5_special.dict.yaml`, `quick5.supplement.dict.yaml`, `essay.txt`, `upstream/`), app-owned wrapper dictionaries (`toheaven_zhuyin.dict.yaml`, `toheaven_quick.dict.yaml`), and original `LICENSE` / `AUTHORS` |
| `ThirdParty/Rime/include/` | Public C API headers & Swift module map for `librime-xcframework` `1.17.0-pack.10.0.0` |
| `ThirdParty/Rime/versions.json` | Exact upstream commits, SHA-256 checksums, and license notes |
| `ThirdParty/Rime/precompiled-data.json` | Expected file sizes and SHA-256 checksums of the precompiled `.bin` dictionary artifacts |
| `Scripts/build-rime-resources.py` | Reproducible offline dictionary compiler and read-only lookup validator |
| `Resources/Keyboard/Japanese/licenses/` | License texts and notices for `AzooKeyKanaKanjiConverter`, `azooKey_dictionary_storage`, and Apple Swift dependencies |
| `ThirdParty/AzooKey/` | Pinned revision manifest (`ToHeaven-vendor.json`), local `Package.swift`, upstream `Package.upstream.swift`, modified `Sources/EfficientNGram/Tokenizer.swift`, and `LICENSE` |

---

## Upstream Components, Copyrights & Licenses

| Component | Copyright / Attribution | Pinned Version / Commit | License | Upstream Source |
| --- | --- | --- | --- | --- |
| `librime` | RIME Developers | `1.17.0` (`33e78140250125871856cdc5b42ddc6a5fcd3cd4`) | BSD-3-Clause | <https://github.com/rime/librime> |
| `librime-xcframework` | librime-xcframework contributors | `1.17.0-pack.10.0.0` (`19be74c28f92d083569a27eb7ab73ae3b54b5036`) | BSD-3-Clause (merged plugins BSD-3-Clause; static vcpkg deps BSD / MIT / Apache-2.0 / BSL-1.0) | <https://github.com/ghostflyby/librime-xcframework> |
| `rime-pinyin-simp` | Gong Chen; derived from Android Pinyin IME | `0c6861ef7420ee780270ca6d993d18d4101049d0` | Apache-2.0 | <https://github.com/rime/rime-pinyin-simp> |
| `OpenCC` data (`s2t`) | BYVoid / OpenCC Contributors | `1.1.9` | Apache-2.0 | <https://github.com/BYVoid/OpenCC> |
| `rime-bopomofo` | Gong Chen / 佛振 | `6085c9a38a4a728047862b33d67eee18aa86f3b9` | LGPL-3.0 | <https://github.com/rime/rime-bopomofo> |
| `rime-terra-pinyin` | Gong Chen, Kunki Chiu; references CC-CEDICT (MDBG) | `723e51bc266cf9464530c1ddedb856aa18e3da34` | LGPL-3.0 + CC-BY-SA-3.0 (CC-CEDICT) | <https://github.com/rime/rime-terra-pinyin> |
| `rime-quick` | Gong Chen; derived from ibus-table (acevery) & Chu Bong-Foo / 朱邦復 | `207d1efcc0dc9574510b61be861544edcf993736` | LGPL-3.0 (Public Domain root work) | <https://github.com/rime/rime-quick> |
| `Jackchows/Cangjie5` (`Cangjie5_special.txt`) | 朱邦復（發明）/ 倉頡之友·馬來西亞（修訂）/ 倉頡五代補完計劃（修訂） | `c9b64e77951cba48bdfa5de8eaedd1a908666b9b` | MIT | <https://github.com/Jackchows/Cangjie5> |
| `rime-essay` | Gong Chen, Kunki Chiu, ksqsf (Chewing, OpenCC, Android Pinyin IME, moedict.tw) | `d95eeae056df429ecf993038c325a216f0b28c5b` | LGPL-3.0 (and upstream Apache-2.0 / CC0-1.0 refs) | <https://github.com/rime/rime-essay> |
| `AzooKeyKanaKanjiConverter` | Miwa / Ensan | `v0.11.2` (`80b8204f1cdfb364bb2ed355cf52c7ebb2519a0c`) | MIT | <https://github.com/azooKey/AzooKeyKanaKanjiConverter> |
| `azooKey_dictionary_storage` | Miwa / ensan | `832fbb0d3039dfaa4b2183956f3d96f6b07eec4d` | Apache-2.0 | <https://github.com/azooKey/azooKey_dictionary_storage> |
| Swift Package dependencies | Apple Inc. (`swift-algorithms` 1.2.1, `swift-collections` 1.1.4, `swift-numerics` 1.1.1) | See `ThirdParty/AzooKey/ToHeaven-vendor.json` | Apache-2.0 | See `ThirdParty/AzooKey/ToHeaven-vendor.json` |

Full license texts — including **GNU GPL v3.0** (incorporated by LGPLv3, `Resources/Keyboard/Rime/licenses/GPL-3.0.txt`), **GNU LGPL v3.0** (`Resources/Keyboard/Rime/licenses/rime-bopomofo.LICENSE` and sibling `.LICENSE` files), **MIT**, **Apache-2.0**, and **BSD-3-Clause** — are preserved verbatim in this directory and inside the app bundle.

---

## Summary of Modifications (2026-11-28)

1. **Rime schemas (`Resources/Keyboard/Rime/toheaven_*.schema.yaml`)**:
   - Removed desktop key bindings, reverse lookup, and optional grammar dependencies.
   - `toheaven_zhuyin.schema.yaml` retains upstream Da-Chien (`zhuyin.yaml`) spelling algebra and tone mapping.
   - `toheaven_quick.schema.yaml` retains upstream head/tail derivation (`derive/^([^z])\w+(\w)$/$1$2/`); its displayed `Z` legend is `"重"` to match Dearward's keyboard design.
   - Candidate selection is handled by the host app UI, so schemas configure `express_editor` with `speller` before `selector`.
2. **Rime dictionary wrappers (`ThirdParty/Rime/source_data/toheaven_zhuyin.dict.yaml`, `toheaven_quick.dict.yaml`)**:
   - Two minimal app-owned import wrappers combine the unmodified upstream tables (`terra_pinyin`, MIT-licensed `cangjie5_special` converted verbatim from `Jackchows/Cangjie5` `Cangjie5_special.txt`, and `quick5.supplement`) with the unmodified shared preset vocabulary (`essay.txt`).
   - No upstream dictionary entries or `essay.txt` lines were edited.
3. **AzooKey local package (`ThirdParty/AzooKey/Package.swift`, `Sources/EfficientNGram/Tokenizer.swift`)**:
   - Builds only `KanaKanjiConverterModule`, `SwiftUtils`, and stub `EfficientNGram` with Apple Swift dependencies (`swift-algorithms`, `swift-collections`, `swift-numerics`).
   - Guarded `EfficientNGram/Tokenizer.swift` behind `#if canImport(SwiftyMarisa) && Zenzai` (matching `Inference.swift` and `Trainer.swift`) and removed the unused `swift-tokenizers` / `Jinja` dependencies and `ku-nlp` tokenizer resource bundle. No neural weights, tokenizer files, `llama.cpp` framework, CLI, or emoji dictionary are bundled.
   - The original upstream manifest is preserved as `ThirdParty/AzooKey/Package.upstream.swift`.

---

## Rebuilding the Precompiled Rime Dictionaries

The precompiled binary tables shipped in Dearward (`Resources/Keyboard/Rime/build/*.bin`) can be rebuilt offline on macOS from the files in this directory:

1. Download `librime-static.xcframework.zip` from the pinned release:
   <https://github.com/ghostflyby/librime-xcframework/releases/tag/1.17.0-pack.10.0.0>
   (Expected archive SHA-256: `9e9923112ee9cee9bb53c25b41e51a2d7ea2ab3d91f34c7c99682224a23718ac`).
2. Extract `librime-static.xcframework` into `keyboard-data/ThirdParty/Rime/librime-static.xcframework`.
3. From `keyboard-data/`, run:

```sh
python3 Scripts/build-rime-resources.py
```

The script compiles `toheaven_pinyin`, `toheaven_zhuyin`, and `toheaven_quick` into `Resources/Keyboard/Rime/build/`, validates read-only candidate lookup for all three schemas, and prints SHA-256 checksums matching `ThirdParty/Rime/precompiled-data.json`.
