# Dearward / ToHeaven Rime data notices

The native Rime engine retains its separate notices in `THIRD_PARTY_NOTICES.md`.
The following input data is compiled into the bundled read-only dictionaries.
The dictionary sources, original schema references and exact SHA-256 provenance
are retained under `ThirdParty/Rime/source_data/` and `ThirdParty/Rime/versions.json`
in the corresponding keyboard data distribution.

| Upstream source | Pinned commit | Preserved notice |
| --- | --- | --- |
| https://github.com/rime/rime-bopomofo | `6085c9a38a4a728047862b33d67eee18aa86f3b9` | `rime-bopomofo.LICENSE`, `rime-bopomofo.AUTHORS` |
| https://github.com/rime/rime-terra-pinyin | `723e51bc266cf9464530c1ddedb856aa18e3da34` | `rime-terra-pinyin.LICENSE`, `rime-terra-pinyin.AUTHORS` |
| https://github.com/rime/rime-quick | `207d1efcc0dc9574510b61be861544edcf993736` | `rime-quick.LICENSE`, `rime-quick.AUTHORS` |
| https://github.com/Jackchows/Cangjie5 | `c9b64e77951cba48bdfa5de8eaedd1a908666b9b` | `cangjie5-mit.LICENSE` |
| https://github.com/rime/rime-essay | `d95eeae056df429ecf993038c325a216f0b28c5b` | `rime-essay.LICENSE`, `rime-essay.AUTHORS` |

Each `rime-*` repository above includes the GNU Lesser General Public License,
version 3. The additional GNU General Public License version 3 text incorporated
by LGPLv3 is included as `GPL-3.0.txt`.

The Cangjie 5 base single-character table (`cangjie5_special.dict.yaml`) is
converted verbatim from `Cangjie5_special.txt` in `Jackchows/Cangjie5` under the
MIT License (`cangjie5-mit.LICENSE`), Copyright (c) 2025 朱邦復（發明）/倉頡之友·
馬來西亞（修訂）/倉頡五代補完計劃（修訂）.

Individual source-file notices also apply. The `terra_pinyin.dict.yaml` header
credits the CC-CEDICT community-maintained dictionary published by MDBG and
states Creative Commons Attribution-ShareAlike 3.0:
https://creativecommons.org/licenses/by-sa/3.0/ . Its upstream header links
https://cc-cedict.org/wiki/ . The original header is retained in the source.
`rime-essay.AUTHORS` identifies refined data from Chewing (LGPL), OpenCC
(Apache-2.0), Android Pinyin IME (Apache-2.0), and moedict.tw (CC0-1.0).

Dearward changes: app-specific schemas remove desktop key bindings, reverse
lookup and optional grammar dependencies. The Zhuyin schema retains upstream
Da-Chien spelling algebra and tone mapping. The Quick schema retains upstream
head/tail derivation; its displayed Z legend is “重” to match the selected app
design. Two small app-owned dictionary wrappers import the unmodified upstream
tables and use the shared preset vocabulary. Original upstream dictionaries
and `essay.txt` are not edited. App candidate selection is handled by the host
UI, so both app schemas use `express_editor` with `speller` before `selector`.

Modification date: 2026-11-28.
