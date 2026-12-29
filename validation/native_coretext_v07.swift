// Native Core Text diagnostic for the exact Akuru Luma 0.7 font files.
//
// Run from the repository root on macOS:
//   swift validation/native_coretext_v07.swift
//
// This tests Apple's shaping engine. It does NOT open or certify Apple Pages.
// Glyphs, positions and advances are compared; the missing-fili input string is
// never rewritten by this program. The fully typed string is a separate control.
//
// Primary API references:
// https://developer.apple.com/documentation/coretext/ctfontcreatewithgraphicsfont(_:_:_:_:)
// https://developer.apple.com/documentation/coretext/ctfontcopyfeatures(_:)
// https://developer.apple.com/documentation/coretext/ctfontcopyfeaturesettings(_:)
// https://developer.apple.com/documentation/coretext/ctrungetglyphs(_:_:_:)
// https://developer.apple.com/fonts/TrueType-Reference-Manual/RM09/AppendixF.html

import Foundation
import CoreText
import CoreGraphics
import CryptoKit
import ImageIO

enum DiagnosticError: Error, CustomStringConvertible {
    case message(String)
    var description: String {
        switch self { case .message(let text): return text }
    }
}

struct Options {
    var normalFont = "fonts/0.7/AkuruLuma07-Regular.ttf"
    var carefulFont = "fonts/0.7/AkuruLuma07Careful-Regular.ttf"
    var outputDirectory = "build/native-coretext-v07"

    static func parse() throws -> Options {
        var options = Options()
        let arguments = Array(CommandLine.arguments.dropFirst())
        var index = 0
        while index < arguments.count {
            let key = arguments[index]
            if key == "--help" || key == "-h" {
                print("Usage: swift validation/native_coretext_v07.swift [--normal-font FILE] [--careful-font FILE] [--output-dir DIRECTORY]")
                exit(0)
            }
            guard index + 1 < arguments.count else {
                throw DiagnosticError.message("Missing value for \(key)")
            }
            let value = arguments[index + 1]
            switch key {
            case "--normal-font": options.normalFont = value
            case "--careful-font": options.carefulFont = value
            case "--output-dir": options.outputDirectory = value
            default: throw DiagnosticError.message("Unknown argument: \(key)")
            }
            index += 2
        }
        return options
    }
}

let pointSize: CGFloat = 72
let positionTolerance = 0.01  // Points; source character indices intentionally differ.
let identityTableNames = ["head", "name", "cmap", "glyf", "hmtx", "GSUB", "GPOS"]

func sha256(_ data: Data) -> String {
    SHA256.hash(data: data).map { String(format: "%02x", $0) }.joined()
}

func tableTag(_ name: String) -> CTFontTableTag {
    name.utf8.reduce(CTFontTableTag(0)) { ($0 << 8) | CTFontTableTag($1) }
}

func tableDigests(_ font: CTFont) -> [String: String] {
    var result: [String: String] = [:]
    for name in identityTableNames {
        if let bytes = CTFontCopyTable(font, tableTag(name), CTFontTableOptions(rawValue: 0)) {
            result[name] = sha256(bytes as Data)
        }
    }
    return result
}

func fontVersion(_ font: CTFont) -> String {
    if let version = CTFontCopyName(font, kCTFontVersionNameKey) { return version as String }
    return "<missing version name>"
}

func jsonSafe(_ value: Any?) -> Any {
    guard let value = value else { return NSNull() }
    if let dictionary = value as? NSDictionary {
        var result: [String: Any] = [:]
        for (key, item) in dictionary { result[String(describing: key)] = jsonSafe(item) }
        return result
    }
    if let array = value as? NSArray { return array.map { jsonSafe($0) } }
    if let string = value as? String { return string }
    if let number = value as? NSNumber { return number }
    if value is NSNull { return NSNull() }
    return String(describing: value)
}

struct LoadedFont {
    let font: CTFont
    let postScriptName: String
    let fileSHA256: String
    let digests: [String: String]
    let metadata: [String: Any]
}

func loadFont(_ path: String, expectedPostScriptName: String) throws -> LoadedFont {
    let url = URL(fileURLWithPath: path)
    let bytes: Data
    do { bytes = try Data(contentsOf: url) }
    catch { throw DiagnosticError.message("Cannot read \(url.lastPathComponent): \(error.localizedDescription)") }
    guard let provider = CGDataProvider(data: bytes as CFData),
          let graphicsFont = CGFont(provider) else {
        throw DiagnosticError.message("Cannot decode \(url.lastPathComponent) as a Core Graphics font")
    }
    // Load bytes directly: do not look up a potentially cached installed family.
    let font = CTFontCreateWithGraphicsFont(graphicsFont, pointSize, nil, nil)
    let postScriptName = CTFontCopyPostScriptName(font) as String
    guard postScriptName == expectedPostScriptName else {
        throw DiagnosticError.message("Wrong font identity in \(url.lastPathComponent): expected \(expectedPostScriptName), received \(postScriptName)")
    }
    let digests = tableDigests(font)
    guard identityTableNames.allSatisfy({ digests[$0] != nil }) else {
        throw DiagnosticError.message("The loaded font is missing an expected identity or layout table: \(postScriptName)")
    }
    let fileHash = sha256(bytes)
    return LoadedFont(font: font, postScriptName: postScriptName, fileSHA256: fileHash, digests: digests, metadata: [
        "file": url.lastPathComponent,
        "file_sha256": fileHash,
        "postscript_name": postScriptName,
        "family_name": CTFontCopyFamilyName(font) as String,
        "version": fontVersion(font),
        "units_per_em": Int(CTFontGetUnitsPerEm(font)),
        "glyph_count": CTFontGetGlyphCount(font),
        "table_sha256": digests,
        "features": jsonSafe(CTFontCopyFeatures(font)),
        "default_feature_settings": jsonSafe(CTFontCopyFeatureSettings(font))
    ])
}

func openTypeSetting(_ tag: String, _ value: Int) -> [String: Any] {
    [kCTFontOpenTypeFeatureTag as String: tag,
     kCTFontOpenTypeFeatureValue as String: value]
}

func withSettings(_ font: CTFont, _ settings: [[String: Any]]) -> CTFont {
    let attributes: [String: Any] = [kCTFontFeatureSettingsAttribute as String: settings]
    let descriptor = CTFontDescriptorCreateWithAttributes(attributes as CFDictionary)
    return CTFontCreateCopyWithAttributes(font, pointSize, nil, descriptor)
}

struct Profile {
    let name: String
    let font: CTFont
    let source: LoadedFont
    let requestedSettings: [[String: Any]]
    var metadata: [String: Any] {
        ["name": name,
         "postscript_name": CTFontCopyPostScriptName(font) as String,
         "requested_settings": requestedSettings,
         "normalized_settings": jsonSafe(CTFontCopyFeatureSettings(font))]
    }
}

struct GlyphRecord {
    let id: UInt16
    let x: Double
    let y: Double
    let advanceX: Double
    let advanceY: Double
    let sourceIndex: Int
    var json: [String: Any] {
        ["glyph": Int(id), "x": x, "y": y,
         "advance_x": advanceX, "advance_y": advanceY,
         "source_utf16_index": sourceIndex]
    }
}

struct ShapedLine {
    let input: String
    let profile: String
    let sourceFileSHA256: String
    let line: CTLine
    let glyphs: [GlyphRecord]
    let runs: [[String: Any]]
    let width: Double
    let exactFontIdentity: Bool
    let hasMissingGlyph: Bool
    var json: [String: Any] {
        ["input": input,
         "input_codepoints": input.unicodeScalars.map { String(format: "U+%04X", $0.value) },
         "profile": profile, "source_file_sha256": sourceFileSHA256, "width": width,
         "exact_font_identity": exactFontIdentity,
         "has_missing_glyph": hasMissingGlyph,
         "glyphs": glyphs.map { $0.json }, "runs": runs]
    }
}

func rightToLeftParagraph() -> CTParagraphStyle {
    var direction = CTWritingDirection.rightToLeft
    return withUnsafePointer(to: &direction) { pointer in
        var setting = CTParagraphStyleSetting(
            spec: .baseWritingDirection,
            valueSize: MemoryLayout<CTWritingDirection>.size,
            value: UnsafeRawPointer(pointer)
        )
        return CTParagraphStyleCreate(&setting, 1)
    }
}

func shape(_ text: String, using profile: Profile) -> ShapedLine {
    let attributes: [NSAttributedString.Key: Any] = [
        NSAttributedString.Key(rawValue: kCTFontAttributeName as String): profile.font,
        NSAttributedString.Key(rawValue: kCTLanguageAttributeName as String): "dv",
        NSAttributedString.Key(rawValue: kCTParagraphStyleAttributeName as String): rightToLeftParagraph(),
        NSAttributedString.Key(rawValue: kCTForegroundColorAttributeName as String): CGColor(gray: 0.08, alpha: 1)
    ]
    let attributed = NSAttributedString(string: text, attributes: attributes)
    let line = CTLineCreateWithAttributedString(attributed as CFAttributedString)
    let rawRuns = CTLineGetGlyphRuns(line) as NSArray
    var records: [GlyphRecord] = []
    var runDetails: [[String: Any]] = []
    var allIdentitiesMatch = true
    for value in rawRuns {
        let run = value as! CTRun
        let count = CTRunGetGlyphCount(run)
        if count == 0 { continue }
        let runAttributes = CTRunGetAttributes(run) as NSDictionary
        var actualName = "<no font attribute>"
        var actualVersion = "<unknown>"
        var actualDigests: [String: String] = [:]
        if let rawFont = runAttributes[kCTFontAttributeName as String] {
            let actualFont = rawFont as! CTFont
            actualName = CTFontCopyPostScriptName(actualFont) as String
            actualVersion = fontVersion(actualFont)
            actualDigests = tableDigests(actualFont)
        }
        let matches = actualName == profile.source.postScriptName && actualDigests == profile.source.digests
        allIdentitiesMatch = allIdentitiesMatch && matches
        let range = CTRunGetStringRange(run)
        runDetails.append([
            "postscript_name": actualName,
            "version": actualVersion,
            "matches_loaded_file": matches,
            "table_sha256": actualDigests,
            "glyph_count": count,
            "source_utf16_location": range.location,
            "source_utf16_length": range.length,
            "run_status": Int(CTRunGetStatus(run).rawValue)
        ])
        var glyphs = Array(repeating: CGGlyph(0), count: count)
        var positions = Array(repeating: CGPoint.zero, count: count)
        var advances = Array(repeating: CGSize.zero, count: count)
        var indices = Array(repeating: CFIndex(0), count: count)
        let all = CFRange(location: 0, length: count)
        glyphs.withUnsafeMutableBufferPointer { CTRunGetGlyphs(run, all, $0.baseAddress!) }
        positions.withUnsafeMutableBufferPointer { CTRunGetPositions(run, all, $0.baseAddress!) }
        advances.withUnsafeMutableBufferPointer { CTRunGetAdvances(run, all, $0.baseAddress!) }
        indices.withUnsafeMutableBufferPointer { CTRunGetStringIndices(run, all, $0.baseAddress!) }
        for index in 0..<count {
            records.append(GlyphRecord(
                id: glyphs[index], x: Double(positions[index].x), y: Double(positions[index].y),
                advanceX: Double(advances[index].width), advanceY: Double(advances[index].height),
                sourceIndex: indices[index]
            ))
        }
    }
    return ShapedLine(
        input: text, profile: profile.name, sourceFileSHA256: profile.source.fileSHA256,
        line: line, glyphs: records, runs: runDetails,
        width: CTLineGetTypographicBounds(line, nil, nil, nil),
        exactFontIdentity: allIdentitiesMatch && !records.isEmpty,
        hasMissingGlyph: records.contains { $0.id == 0 }
    )
}

func close(_ left: Double, _ right: Double) -> Bool {
    abs(left - right) <= positionTolerance
}

func sameGlyphGeometry(_ left: ShapedLine, _ right: ShapedLine) -> Bool {
    guard left.sourceFileSHA256 == right.sourceFileSHA256,
          left.exactFontIdentity, right.exactFontIdentity,
          !left.hasMissingGlyph, !right.hasMissingGlyph,
          left.glyphs.count == right.glyphs.count, close(left.width, right.width) else { return false }
    // Compare glyph-ID/geometry multisets. RTL cluster storage order and source
    // indices may differ when a mark was supplied by GSUB instead of being typed.
    // Every glyph still needs a one-to-one match; duplicates cannot be discarded.
    var unmatched = right.glyphs
    for glyph in left.glyphs {
        guard let index = unmatched.firstIndex(where: {
            $0.id == glyph.id && close($0.x, glyph.x) && close($0.y, glyph.y)
            && close($0.advanceX, glyph.advanceX) && close($0.advanceY, glyph.advanceY)
        }) else { return false }
        unmatched.remove(at: index)
    }
    return unmatched.isEmpty
}

func drawLabel(_ text: String, in context: CGContext, at point: CGPoint, size: CGFloat = 18) {
    let font = CTFontCreateWithName("Helvetica" as CFString, size, nil)
    let attributes: [NSAttributedString.Key: Any] = [
        NSAttributedString.Key(rawValue: kCTFontAttributeName as String): font,
        NSAttributedString.Key(rawValue: kCTForegroundColorAttributeName as String): CGColor(gray: 0.15, alpha: 1)
    ]
    let label = NSAttributedString(string: text, attributes: attributes)
    let line = CTLineCreateWithAttributedString(label as CFAttributedString)
    context.textPosition = point
    CTLineDraw(line, context)
}

func saveProof(_ rows: [(String, ShapedLine)], to url: URL, passed: Bool) throws {
    let width = 1600
    let rowHeight = 175
    let height = 190 + rows.count * rowHeight
    guard let context = CGContext(
        data: nil, width: width, height: height, bitsPerComponent: 8,
        bytesPerRow: width * 4, space: CGColorSpaceCreateDeviceRGB(),
        bitmapInfo: CGImageAlphaInfo.premultipliedLast.rawValue
    ) else { throw DiagnosticError.message("Cannot create the native PNG context") }
    context.setFillColor(CGColor(gray: 1, alpha: 1))
    context.fill(CGRect(x: 0, y: 0, width: CGFloat(width), height: CGFloat(height)))
    context.textMatrix = .identity
    drawLabel("Akuru Luma 0.7 - native Core Text proof", in: context,
              at: CGPoint(x: 60, y: CGFloat(height - 55)), size: 30)
    drawLabel("Engine checks: \(passed ? "PASS" : "FAIL") | Apple Pages GUI was not tested.", in: context,
              at: CGPoint(x: 60, y: CGFloat(height - 90)))
    drawLabel("Each sample below was drawn from its actual tested CTLine. Input text was not rewritten.",
              in: context, at: CGPoint(x: 60, y: CGFloat(height - 120)), size: 16)
    for (index, row) in rows.enumerated() {
        let top = height - 165 - index * rowHeight
        drawLabel(row.0, in: context, at: CGPoint(x: 60, y: CGFloat(top)), size: 18)
        context.textPosition = CGPoint(x: CGFloat(width) - 90 - CGFloat(row.1.width), y: CGFloat(top - 100))
        CTLineDraw(row.1.line, context)
        context.setStrokeColor(CGColor(gray: 0.88, alpha: 1))
        context.setLineWidth(1)
        context.move(to: CGPoint(x: 60, y: CGFloat(top - 138)))
        context.addLine(to: CGPoint(x: CGFloat(width - 60), y: CGFloat(top - 138)))
        context.strokePath()
    }
    guard let image = context.makeImage(),
          let destination = CGImageDestinationCreateWithURL(url as CFURL, "public.png" as CFString, 1, nil) else {
        throw DiagnosticError.message("Cannot create the native PNG destination")
    }
    CGImageDestinationAddImage(destination, image, nil)
    guard CGImageDestinationFinalize(destination) else {
        throw DiagnosticError.message("Cannot write the native PNG proof")
    }
}

var assertions: [[String: Any]] = []
var shapes: [String: ShapedLine] = [:]
var report: [String: Any] = [
    "schema_version": 1,
    "engine": "Apple Core Text",
    "pages_gui_tested": false,
    "scope": "The checked-in TTF files, loaded directly from their bytes. Native engine behavior only; this does not certify Pages, editing, PDF export or other macOS versions.",
    "timestamp_utc": ISO8601DateFormatter().string(from: Date()),
    "operating_system": ProcessInfo.processInfo.operatingSystemVersionString,
    "point_size": Double(pointSize),
    "position_tolerance_points": positionTolerance,
    "comparison": "Same-font glyph IDs, positions and advances; source character indices are recorded but excluded from visual equivalence."
]
#if arch(arm64)
report["architecture"] = "arm64"
#elseif arch(x86_64)
report["architecture"] = "x86_64"
#else
report["architecture"] = "other"
#endif

func check(_ name: String, _ passed: Bool, _ detail: String) {
    assertions.append(["name": name, "passed": passed, "detail": detail])
}

func capture(_ key: String, _ text: String, _ profile: Profile) -> ShapedLine {
    let result = shape(text, using: profile)
    shapes[key] = result
    check(key + ".font_identity", result.exactFontIdentity,
          "Every nonempty run must match the loaded PostScript name and all identity/layout table hashes.")
    check(key + ".no_missing_glyph", !result.hasMissingGlyph,
          "Glyph zero must not be used as a substitute for missing coverage.")
    return result
}

var outputURL = URL(fileURLWithPath: Options().outputDirectory, isDirectory: true)
var exitCode: Int32 = 1
do {
    let options = try Options.parse()
    outputURL = URL(fileURLWithPath: options.outputDirectory, isDirectory: true)
    try FileManager.default.createDirectory(at: outputURL, withIntermediateDirectories: true)
    let normal = try loadFont(options.normalFont, expectedPostScriptName: "AkuruLuma07-Regular")
    let careful = try loadFont(options.carefulFont, expectedPostScriptName: "AkuruLuma07Careful-Regular")
    report["fonts"] = ["normal": normal.metadata, "careful": careful.metadata]

    let optionalTags = ["ss01", "ss02", "ss03", "ss04", "ss05", "tnum"]
    let offSettings = optionalTags.map { openTypeSetting($0, 0) }
    let explicitSettings = optionalTags.map { openTypeSetting($0, $0 == "ss01" ? 1 : 0) }
    var appleSettings = optionalTags.filter { $0 != "ss01" }.map { openTypeSetting($0, 0) }
    appleSettings.append([
        kCTFontFeatureTypeIdentifierKey as String: 35,
        kCTFontFeatureSelectorIdentifierKey as String: 2
    ])
    let carefulDisabledSettings = offSettings + [openTypeSetting("calt", 0)]
    let normalDefault = Profile(name: "normal_default", font: normal.font, source: normal, requestedSettings: [])
    let normalOff = Profile(name: "normal_optional_features_off", font: withSettings(normal.font, offSettings), source: normal, requestedSettings: offSettings)
    let normalSS01 = Profile(name: "normal_opentype_ss01", font: withSettings(normal.font, explicitSettings), source: normal, requestedSettings: explicitSettings)
    let normalApple = Profile(name: "normal_apple_type35_selector2", font: withSettings(normal.font, appleSettings), source: normal, requestedSettings: appleSettings)
    let carefulDefault = Profile(name: "careful_default", font: careful.font, source: careful, requestedSettings: [])
    let carefulTesterSettings = offSettings + [openTypeSetting("calt", 1)]
    let carefulTester = Profile(name: "careful_calt_on_optional_features_off", font: withSettings(careful.font, carefulTesterSettings), source: careful, requestedSettings: carefulTesterSettings)
    let carefulDisabled = Profile(name: "careful_calt_and_optional_features_off", font: withSettings(careful.font, carefulDisabledSettings), source: careful, requestedSettings: carefulDisabledSettings)
    report["profiles"] = [normalDefault, normalOff, normalSS01, normalApple, carefulDefault, carefulTester, carefulDisabled].map { $0.metadata }

    let missing = "ދިވެހ"
    let completed = "ދިވެހި"
    let contexts: [(String, String, String)] = [
        ("isolated", missing, completed),
        ("trailing_space", missing + " ", completed + " "),
        ("sentence", "މި " + missing + " ބަސް.", "މި " + completed + " ބަސް."),
        ("nbsp", "މި\u{00A0}" + missing + "\u{00A0}ބަސް.", "މި\u{00A0}" + completed + "\u{00A0}ބަސް.")
    ]
    for (name, input, expected) in contexts {
        let off = capture(name + ".off", input, normalOff)
        let reference = capture(name + ".typed_reference", expected, normalOff)
        let explicit = capture(name + ".ss01", input, normalSS01)
        let apple = capture(name + ".apple_selector", input, normalApple)
        let automatic = capture(name + ".careful_default", input, carefulDefault)
        let carefulReference = capture(name + ".careful_typed_reference", expected, carefulDefault)
        let testerRoute = capture(name + ".careful_tester_settings", input, carefulTester)
        check(name + ".off_differs_from_completed", !sameGlyphGeometry(off, reference),
              "The control must distinguish the original input from the fully typed result.")
        check(name + ".opentype_ss01_matches_typed", sameGlyphGeometry(explicit, reference),
              "Explicit OpenType ss01 must produce the same glyph IDs and geometry as the fully typed control in the normal font.")
        check(name + ".apple_selector_matches_typed", sameGlyphGeometry(apple, reference),
              "Apple Stylistic Alternatives type 35, selector 2 must produce the same glyph IDs and geometry as the typed control.")
        check(name + ".careful_default_matches_typed", sameGlyphGeometry(automatic, carefulReference),
              "The Careful font must supply the supported fili with default settings; comparison uses that same Careful font.")
        check(name + ".careful_tester_settings_match_typed", sameGlyphGeometry(testerRoute, carefulReference),
              "Careful calt must still work when ss01 and the other optional sets are explicitly off, matching the browser tester's settings.")
    }
    let originalDefault = capture("isolated.normal_default", missing, normalDefault)
    check("normal_default_does_not_complete", sameGlyphGeometry(originalDefault, shapes["isolated.off"]!),
          "The regular font must keep completion optional.")
    let carefulOff = capture("isolated.careful_disabled", missing, carefulDisabled)
    check("careful_default_changes_supported_input", !sameGlyphGeometry(carefulOff, shapes["isolated.careful_default"]!),
          "A meaningful Careful positive test must differ when calt and optional features are disabled.")

    let unsupported: [(String, String)] = [
        ("unsupported_spaces", "ވދނ ސލމ"),
        ("unsupported_original_nbsp", "ވދނ\u{00A0} ސލމ")
    ]
    for (name, input) in unsupported {
        let off = capture(name + ".off", input, normalOff)
        let explicit = capture(name + ".ss01", input, normalSS01)
        let apple = capture(name + ".apple_selector", input, normalApple)
        let automatic = capture(name + ".careful_default", input, carefulDefault)
        let automaticOff = capture(name + ".careful_disabled", input, carefulDisabled)
        let testerRoute = capture(name + ".careful_tester_settings", input, carefulTester)
        check(name + ".ss01_abstains", sameGlyphGeometry(explicit, off),
              "Unsupported bare words must not acquire guessed fili.")
        check(name + ".apple_selector_abstains", sameGlyphGeometry(apple, off),
              "The Apple selector must also leave unsupported input unchanged.")
        check(name + ".careful_default_abstains", sameGlyphGeometry(automatic, automaticOff),
              "The Careful font must leave these unsupported inputs unchanged. They contain no intended calt spacing contexts.")
        check(name + ".careful_tester_settings_abstain", sameGlyphGeometry(testerRoute, automaticOff),
              "The explicit tester settings must also leave unsupported bare words unchanged.")
    }

    let corePassed = assertions.allSatisfy { ($0["passed"] as? Bool) == true }
    let proofRows: [(String, ShapedLine)] = [
        ("Regular - original input, optional features off", shapes["isolated.off"]!),
        ("Regular - identical input, OpenType ss01 enabled", shapes["isolated.ss01"]!),
        ("Regular - identical input, Apple type 35 / selector 2", shapes["isolated.apple_selector"]!),
        ("Careful - identical input, default settings", shapes["isolated.careful_default"]!),
        ("Regular - separately typed complete word (control)", shapes["isolated.typed_reference"]!),
        ("Careful - unsupported bare words, expected unchanged", shapes["unsupported_spaces.careful_default"]!)
    ]
    do {
        try saveProof(proofRows, to: outputURL.appendingPathComponent("native-coretext-v07.png"), passed: corePassed)
        report["proof_png"] = "native-coretext-v07.png"
        check("native_proof_written", true, "The PNG contains actual Core Text CTLine rendering from this run.")
    } catch {
        check("native_proof_written", false, String(describing: error))
    }
} catch {
    report["fatal_error"] = String(describing: error)
    check("diagnostic_completed", false, String(describing: error))
}

let failures = assertions.filter { ($0["passed"] as? Bool) != true }
let passed = !assertions.isEmpty && failures.isEmpty
report["passed"] = passed
report["assertion_count"] = assertions.count
report["failed_assertion_count"] = failures.count
report["assertions"] = assertions
report["shapes"] = shapes.mapValues { $0.json }
do {
    try FileManager.default.createDirectory(at: outputURL, withIntermediateDirectories: true)
    let data = try JSONSerialization.data(withJSONObject: report, options: [.prettyPrinted, .sortedKeys, .withoutEscapingSlashes])
    try data.write(to: outputURL.appendingPathComponent("native-coretext-v07.json"), options: .atomic)
    let summary: [String: Any] = [
        "passed": passed, "engine": "Apple Core Text", "pages_gui_tested": false,
        "assertion_count": assertions.count,
        "failed_assertions": failures.map { $0["name"] as? String ?? "<unnamed>" },
        "report": "native-coretext-v07.json"
    ]
    let summaryData = try JSONSerialization.data(withJSONObject: summary, options: [.sortedKeys, .withoutEscapingSlashes])
    print(String(decoding: summaryData, as: UTF8.self))
    exitCode = passed ? 0 : 1
} catch {
    fputs("Could not write native Core Text report: \(error.localizedDescription)\n", stderr)
}
exit(exitCode)
