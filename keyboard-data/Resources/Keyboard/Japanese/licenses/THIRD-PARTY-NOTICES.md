# Japanese keyboard acknowledgements

The kana-kanji converter is AzooKeyKanaKanjiConverter v0.11.2, copyright
2023 Miwa / Ensan, under the MIT License. The Japanese dictionary is from
azooKey_dictionary_storage, copyright 2024 Miwa / ensan, under Apache-2.0.
Their license texts and the licenses for the compiled Swift dependencies
(swift-algorithms, swift-collections, swift-numerics, all under Apache-2.0)
are included in this directory. Exact source revisions are recorded in
ThirdParty/AzooKey/ToHeaven-vendor.json in the corresponding source
distribution.

ToHeaven builds AzooKeyKanaKanjiConverter in ordinary dictionary mode only:
EfficientNGram's unused neural tokenizer dependency (swift-tokenizers / Jinja)
and its ku-nlp/gpt2-small-japanese-char tokenizer resource bundle are excluded.
No neural model weights or tokenizer files are bundled, downloaded, or loaded.
