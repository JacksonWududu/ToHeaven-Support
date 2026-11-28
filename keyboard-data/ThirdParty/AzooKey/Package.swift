// swift-tools-version: 6.1
import PackageDescription

// Ordinary converter only. Package.upstream.swift records the original manifest.
// Optional neural binaries, tokenizer resources, CLI and emoji data are not part of this product.
let settings: [SwiftSetting] = [
    .enableUpcomingFeature("ExistentialAny"),
    .enableUpcomingFeature("MemberImportVisibility"),
    .enableUpcomingFeature("InternalImportsByDefault")
]
let package = Package(
    name: "AzooKeyKanaKanjiConverter",
    platforms: [.iOS(.v17), .macOS(.v13)],
    products: [.library(name: "KanaKanjiConverterModule", targets: ["KanaKanjiConverterModule"])],
    dependencies: [
        .package(url: "https://github.com/apple/swift-algorithms", exact: "1.2.1"),
        .package(url: "https://github.com/apple/swift-collections", exact: "1.1.4")
    ],
    targets: [
        .target(name: "SwiftUtils", dependencies: [
            .product(name: "Algorithms", package: "swift-algorithms")
        ], swiftSettings: settings),
        .target(name: "EfficientNGram", dependencies: [], swiftSettings: settings),
        .target(name: "KanaKanjiConverterModule", dependencies: [
            "SwiftUtils", "EfficientNGram",
            .product(name: "Algorithms", package: "swift-algorithms"),
            .product(name: "Collections", package: "swift-collections")
        ], swiftSettings: settings)
    ]
)
