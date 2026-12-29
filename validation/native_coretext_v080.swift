// Native Core Text diagnostic for Akuru Luma 0.800 and its Separate control.
// The preserved 0.700 completion fixtures remain explicit legacy controls.
//
// Run from the repository root on macOS:
//   swift validation/native_coretext_v080.swift
//   swift validation/native_coretext_v080.swift \
//     --joined-font fonts/0.8/AkuruLuma080-Regular.ttf \
//     --joined-reference-font fonts/0.8/AkuruLuma080Separate-Regular.ttf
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
// https://developer.apple.com/documentation/coretext/ctfontcopynameforglyph(_:_:)
// https://developer.apple.com/documentation/coretext/ctfontgetglyphwithname(_:_:)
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
    var joinedFont: String? = "fonts/0.8/AkuruLuma080-Regular.ttf"
    var joinedReferenceFont = "fonts/0.8/AkuruLuma080Separate-Regular.ttf"
    var previousFont = "fonts/0.7.1/AkuruLuma071-Regular.ttf"
    var outputDirectory = "build/native-coretext-v080"

    static func parse() throws -> Options {
        var options = Options()
        let arguments = Array(CommandLine.arguments.dropFirst())
        var index = 0
        while index < arguments.count {
            let key = arguments[index]
            if key == "--help" || key == "-h" {
                print("Usage: swift validation/native_coretext_v080.swift [--normal-font FILE] [--careful-font FILE] [--joined-font FILE] [--joined-reference-font FILE] [--previous-font FILE] [--output-dir DIRECTORY]")
                exit(0)
            }
            guard index + 1 < arguments.count else {
                throw DiagnosticError.message("Missing value for \(key)")
            }
            let value = arguments[index + 1]
            switch key {
            case "--normal-font": options.normalFont = value
            case "--careful-font": options.carefulFont = value
            case "--joined-font": options.joinedFont = value
            case "--joined-reference-font": options.joinedReferenceFont = value
            case "--previous-font": options.previousFont = value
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
    let name: String?
    let x: Double
    let y: Double
    let advanceX: Double
    let advanceY: Double
    let sourceIndex: Int
    var json: [String: Any] {
        ["glyph": Int(id), "glyph_name": jsonSafe(name), "x": x, "y": y,
         "advance_x": advanceX, "advance_y": advanceY,
         "source_utf16_index": sourceIndex]
    }
}

struct ShapedLine {
    let input: String
    let profile: String
    let languageAttribute: String?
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
         "language_attribute": jsonSafe(languageAttribute),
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

func shape(_ text: String, using profile: Profile, language: String? = "dv") -> ShapedLine {
    var attributes: [NSAttributedString.Key: Any] = [
        NSAttributedString.Key(rawValue: kCTFontAttributeName as String): profile.font,
        NSAttributedString.Key(rawValue: kCTParagraphStyleAttributeName as String): rightToLeftParagraph(),
        NSAttributedString.Key(rawValue: kCTForegroundColorAttributeName as String): CGColor(gray: 0.08, alpha: 1)
    ]
    if let language = language {
        attributes[NSAttributedString.Key(rawValue: kCTLanguageAttributeName as String)] = language
    }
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
        var actualRunFont: CTFont? = nil
        if let rawFont = runAttributes[kCTFontAttributeName as String] {
            let actualFont = rawFont as! CTFont
            actualRunFont = actualFont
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
                id: glyphs[index], name: actualRunFont.flatMap { glyphName($0, glyphs[index]) },
                x: Double(positions[index].x), y: Double(positions[index].y),
                advanceX: Double(advances[index].width), advanceY: Double(advances[index].height),
                sourceIndex: indices[index]
            ))
        }
    }
    return ShapedLine(
        input: text, profile: profile.name, languageAttribute: language,
        sourceFileSHA256: profile.source.fileSHA256,
        line: line, glyphs: records, runs: runDetails,
        width: CTLineGetTypographicBounds(line, nil, nil, nil),
        exactFontIdentity: allIdentitiesMatch && !records.isEmpty,
        hasMissingGlyph: records.contains { $0.id == 0 }
    )
}

func glyphName(_ font: CTFont, _ glyph: CGGlyph) -> String? {
    guard let name = CTFontCopyNameForGlyph(font, glyph) else { return nil }
    return name as String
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

func sameNamedGlyphGeometry(_ left: ShapedLine, _ right: ShapedLine,
                            leftFont: LoadedFont, rightFont: LoadedFont) -> Bool {
    // Deliberate cross-profile comparison. It is permitted only when these
    // exact files have identical outline, advance and character-mapping tables.
    // Their PostScript names and GSUB default-feature wiring may differ.
    guard left.sourceFileSHA256 == leftFont.fileSHA256,
          right.sourceFileSHA256 == rightFont.fileSHA256,
          ["glyf", "hmtx", "cmap"].allSatisfy({
              leftFont.digests[$0] != nil && leftFont.digests[$0] == rightFont.digests[$0]
          }),
          left.exactFontIdentity, right.exactFontIdentity,
          !left.hasMissingGlyph, !right.hasMissingGlyph,
          left.glyphs.count == right.glyphs.count, close(left.width, right.width),
          left.glyphs.allSatisfy({ $0.name != nil }),
          right.glyphs.allSatisfy({ $0.name != nil }) else { return false }
    var unmatched = right.glyphs
    for glyph in left.glyphs {
        guard let index = unmatched.firstIndex(where: {
            $0.name == glyph.name && close($0.x, glyph.x) && close($0.y, glyph.y)
            && close($0.advanceX, glyph.advanceX) && close($0.advanceY, glyph.advanceY)
        }) else { return false }
        unmatched.remove(at: index)
    }
    return unmatched.isEmpty
}

func outlineDigest(_ font: CTFont, _ glyph: CGGlyph) -> String? {
    guard glyph != 0, let path = CTFontCreatePathForGlyph(font, glyph, nil) else { return nil }
    var commands: [[Double]] = []
    path.applyWithBlock { pointer in
        let element = pointer.pointee
        let count: Int
        switch element.type {
        case .moveToPoint, .addLineToPoint: count = 1
        case .addQuadCurveToPoint: count = 2
        case .addCurveToPoint: count = 3
        case .closeSubpath: count = 0
        @unknown default: count = 0
        }
        var command = [Double(element.type.rawValue)]
        for index in 0..<count {
            command.append(Double(element.points[index].x))
            command.append(Double(element.points[index].y))
        }
        commands.append(command)
    }
    guard !commands.isEmpty,
          let bytes = try? JSONSerialization.data(withJSONObject: commands, options: []) else { return nil }
    return sha256(bytes)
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

func saveProof(_ rows: [(String, ShapedLine)], to url: URL, passed: Bool,
               title: String = "Akuru Luma 0.7 - native Core Text proof") throws {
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
    drawLabel(title, in: context,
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
    "schema_version": 2,
    "engine": "Apple Core Text",
    "pages_gui_tested": false,
    "scope": "The checked-in TTF files, loaded directly from their bytes. Native engine behavior only; this does not certify Pages, editing, PDF export or other macOS versions.",
    "timestamp_utc": ISO8601DateFormatter().string(from: Date()),
    "operating_system": ProcessInfo.processInfo.operatingSystemVersionString,
    "point_size": Double(pointSize),
    "position_tolerance_points": positionTolerance,
    "comparison": "Same-font glyph IDs, positions and advances; source character indices are recorded but excluded from visual equivalence. Joined-profile cross-font comparisons additionally require identical glyf/hmtx/cmap tables and named-glyph/geometry agreement.",
    "joined_profile_tested": false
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

func capture(_ key: String, _ text: String, _ profile: Profile, language: String? = "dv") -> ShapedLine {
    let result = shape(text, using: profile, language: language)
    shapes[key] = result
    check(key + ".font_identity", result.exactFontIdentity,
          "Every nonempty run must match the loaded PostScript name and all identity/layout table hashes.")
    check(key + ".no_missing_glyph", !result.hasMissingGlyph,
          "Glyph zero must not be used as a substitute for missing coverage.")
    return result
}

func captureJoined(_ key: String, _ text: String, _ profile: Profile) -> ShapedLine {
    // No language attribute or application-side feature activation is needed
    // for the Joined font's untouched-default path.
    capture(key, text, profile, language: nil)
}

func runJoinedChecks(_ options: Options, baseline: LoadedFont) throws -> [(String, ShapedLine)] {
    guard let joinedPath = options.joinedFont else { return [] }
    let joined = try loadFont(joinedPath, expectedPostScriptName: "AkuruLuma080-Regular")
    let reference = try loadFont(options.joinedReferenceFont, expectedPostScriptName: "AkuruLuma080Separate-Regular")
    let previous = try loadFont(options.previousFont, expectedPostScriptName: "AkuruLuma071-Regular")
    report["joined_profile_tested"] = true
    report["joined_scope"] = "Untouched font defaults, no explicit language attribute, original Unicode input, and a right-to-left paragraph. Additional explicit feature paths are controls. This is Core Text, not Pages GUI."
    var fonts = report["fonts"] as? [String: Any] ?? [:]
    fonts["joined"] = joined.metadata
    fonts["joined_reference"] = reference.metadata
    fonts["previous071"] = previous.metadata
    report["fonts"] = fonts

    let optionalTags = ["ss01", "ss02", "ss03", "ss04", "ss05", "tnum"]
    let optionalOff = optionalTags.map { openTypeSetting($0, 0) }
    let explicitJoin = optionalTags.map { openTypeSetting($0, $0 == "ss04" ? 1 : 0) }
    let allJoinOff = optionalOff + [openTypeSetting("calt", 0), openTypeSetting("liga", 0)]
    let noCalt = optionalOff + [openTypeSetting("calt", 0)]
    let noLiga = optionalOff + [openTypeSetting("liga", 0)]
    let joinedDefault = Profile(name: "joined080_untouched_default", font: joined.font,
                                source: joined, requestedSettings: [])
    let referenceDefault = Profile(name: "separate080_untouched_default", font: reference.font,
                                   source: reference, requestedSettings: [])
    let joinedExplicit = Profile(name: "joined080_explicit_ss04", font: withSettings(joined.font, explicitJoin),
                                 source: joined, requestedSettings: explicitJoin)
    let referenceExplicit = Profile(name: "separate080_explicit_ss04", font: withSettings(reference.font, explicitJoin),
                                    source: reference, requestedSettings: explicitJoin)
    let legacyExplicit = Profile(name: "previous071_ss04", font: withSettings(previous.font, explicitJoin),
                                  source: previous, requestedSettings: explicitJoin)
    let joinedOptionalOff = Profile(name: "joined080_optional_features_off", font: withSettings(joined.font, optionalOff),
                                   source: joined, requestedSettings: optionalOff)
    let joinedDisabled = Profile(name: "joined080_calt_liga_ss04_off", font: withSettings(joined.font, allJoinOff),
                                 source: joined, requestedSettings: allJoinOff)
    let joinedLigaOnly = Profile(name: "joined080_calt_off_liga_default", font: withSettings(joined.font, noCalt),
                                 source: joined, requestedSettings: noCalt)
    let joinedCaltOnly = Profile(name: "joined080_liga_off_calt_default", font: withSettings(joined.font, noLiga),
                                 source: joined, requestedSettings: noLiga)
    var profiles = report["profiles"] as? [[String: Any]] ?? []
    profiles += [joinedDefault, referenceDefault, joinedExplicit, referenceExplicit, legacyExplicit,
                 joinedOptionalOff, joinedDisabled, joinedLigaOnly, joinedCaltOnly].map { $0.metadata }
    report["profiles"] = profiles

    let pairKeys = ["0789_0782", "0789_0787", "0789_078E", "0789_0780"]
    var namesByPair: [String: [String]] = [:]
    for pair in pairKeys {
        namesByPair[pair] = ["00", "01", "10", "11"].flatMap {
            ["conn.lig.\(pair).\($0)", "conn.lig.\(pair).\($0)f"]
        }
    }
    var joinedIDs: [String: UInt16] = [:]
    var referenceIDs: [String: UInt16] = [:]
    for name in namesByPair.values.flatMap({ $0 }).sorted() {
        joinedIDs[name] = CTFontGetGlyphWithName(joined.font, name as CFString)
        referenceIDs[name] = CTFontGetGlyphWithName(reference.font, name as CFString)
    }
    check("joined080.named_ligature_inventory", joinedIDs.count == 32 && referenceIDs.count == 32
          && joinedIDs.values.allSatisfy({ $0 != 0 }) && referenceIDs.values.allSatisfy({ $0 != 0 }),
          "All 16 concrete pair forms and 16 eligibility copies must be addressable by glyph name in both exact fonts.")
    report["joined_named_glyphs"] = ["joined": joinedIDs.mapValues { Int($0) },
                                     "normal_reference": referenceIDs.mapValues { Int($0) }]
    check("joined080.shared_outline_and_metric_tables", ["glyf", "hmtx", "cmap"].allSatisfy({
        joined.digests[$0] != nil && joined.digests[$0] == reference.digests[$0]
    }), "Separate 0.800 and default 0.800 must contain the same drawings, advances and character mappings; their default feature wiring differs.")

    // Protect the original alphabet and fili separately from redesigned pair
    // glyphs. Core Text paths are expanded, so compound outlines are included.
    var preserved: [[String: Any]] = []
    for codepoint in Array(0x0780...0x07B1) {
        for suffix in ["", ".hand"] {
            let name = String(format: "uni%04X", codepoint) + suffix
            let before = CTFontGetGlyphWithName(previous.font, name as CFString)
            if before == 0 { continue }
            let after = CTFontGetGlyphWithName(reference.font, name as CFString)
            let baselineOutline = outlineDigest(previous.font, before)
            let newOutline = outlineDigest(reference.font, after)
            let unchanged = baselineOutline != nil && baselineOutline == newOutline
            preserved.append(["glyph_name": name, "unchanged": unchanged,
                              "baseline_outline_sha256": jsonSafe(baselineOutline),
                              "joined_release_outline_sha256": jsonSafe(newOutline)])
            check("joined080.original_outline.\(name)", unchanged,
                  "The original single-letter or fili drawing must match 0.710; only the selected pair compositions are redesigned.")
        }
    }
    check("joined080.original_outline_coverage", preserved.count >= 50,
          "The native outline comparison must cover the complete mapped Thaana range, not an empty subset.")
    report["joined_original_outline_checks"] = preserved

    var redesigned: [[String: Any]] = []
    for name in joinedIDs.keys.filter({ !$0.hasSuffix("f") }).sorted() {
        let before = CTFontGetGlyphWithName(previous.font, name as CFString)
        let after = CTFontGetGlyphWithName(reference.font, name as CFString)
        let oldOutline = outlineDigest(previous.font, before)
        let newOutline = outlineDigest(reference.font, after)
        let changed = oldOutline != nil && newOutline != nil && oldOutline != newOutline
        redesigned.append(["glyph_name": name, "changed": changed,
                           "old_ss04_outline_sha256": jsonSafe(oldOutline),
                           "refined_outline_sha256": jsonSafe(newOutline)])
        check("joined080.redesigned_pair.\(name)", changed,
              "The new pair drawing must differ from the old 0.710 ss04 form; default activation alone is not a drawing improvement.")
    }
    check("joined080.redesigned_pair_coverage", redesigned.count == 16,
          "All sixteen redesigned pair forms must be compared with their old 0.710 counterparts.")
    report["joined_pair_redesign_checks"] = redesigned

    let joinedIDSet = Set(joinedIDs.values.filter { $0 != 0 })
    let referenceIDSet = Set(referenceIDs.values.filter { $0 != 0 })
    let filiNames = Set((0x07A6...0x07B0).map { String(format: "uni%04X", $0) })
    func joinCount(_ line: ShapedLine, _ ids: Set<UInt16>) -> Int {
        line.glyphs.filter { ids.contains($0.id) }.count
    }
    func markCount(_ line: ShapedLine) -> Int {
        line.glyphs.filter { $0.name.map { filiNames.contains($0) } ?? false }.count
    }

    let positives: [(String, String, String)] = [
        ("meemu_noonu_above", "މަނަ", "0789_0782"),
        ("meemu_alifu_mixed", "މައި", "0789_0787"),
        ("meemu_gaafu_above", "މަގަ", "0789_078E"),
        ("meemu_haa_above", "މަހަ", "0789_0780"),
        ("meemu_noonu_below", "މިނި", "0789_0782"),
        ("meemu_gaafu_mixed", "މަގު", "0789_078E"),
        ("meemu_haa_below_above", "މިހަ", "0789_0780"),
        ("bare_pair_no_added_fili", "މނ", "0789_0782")
    ]
    var proof: [(String, ShapedLine)] = []
    for (name, text, pair) in positives {
        let key = "joined080." + name
        let automatic = captureJoined(key + ".default", text, joinedDefault)
        let explicit = captureJoined(key + ".explicit_ss04", text, joinedExplicit)
        let regular = captureJoined(key + ".regular_default", text, referenceDefault)
        let regularOn = captureJoined(key + ".regular_ss04", text, referenceExplicit)
        let optionalOff = captureJoined(key + ".optional_off", text, joinedOptionalOff)
        let disabled = captureJoined(key + ".all_joining_off", text, joinedDisabled)
        let ligaOnly = captureJoined(key + ".liga_only", text, joinedLigaOnly)
        let caltOnly = captureJoined(key + ".calt_only", text, joinedCaltOnly)
        let expectedIDs = Set(namesByPair[pair]!.compactMap { joinedIDs[$0] }.filter { $0 != 0 })
        check(key + ".default_has_concrete_pair_glyph",
              joinCount(automatic, joinedIDSet) == 1 && joinCount(automatic, expectedIDs) == 1,
              "Untouched Joined defaults must emit exactly one named \(pair) ligature. Equal no-op paths cannot satisfy this check.")
        check(key + ".regular_default_has_no_join", joinCount(regular, referenceIDSet) == 0,
              "The Separate 0.800 font must keep joining optional.")
        check(key + ".disabled_has_no_join", joinCount(disabled, joinedIDSet) == 0,
              "Disabling calt, liga and ss04 must remove the selected-pair substitution.")
        check(key + ".default_differs_from_disabled", !sameGlyphGeometry(automatic, disabled),
              "The automatic join must be a real substitution, not merely two equal outputs.")
        check(key + ".matches_explicit_ss04", sameGlyphGeometry(automatic, explicit),
              "Explicit ss04 in the Joined font must not duplicate or distort its default ligature.")
        check(key + ".works_with_optional_sets_off", sameGlyphGeometry(automatic, optionalOff),
              "Joining must remain automatic even when ss04 and all optional stylistic sets are explicitly off.")
        check(key + ".matches_regular_ss04", sameNamedGlyphGeometry(automatic, regularOn,
              leftFont: joined, rightFont: reference),
              "Joined defaults must match the same redesigned pair in Separate 0.800 with ss04 enabled, after verifying matching drawing/metric tables.")
        check(key + ".liga_route_still_joins", joinCount(ligaOnly, expectedIDs) == 1,
              "With calt and ss04 disabled, standard liga must still emit the correct selected pair; contextual component variants may differ.")
        check(key + ".calt_route_still_joins", joinCount(caltOnly, expectedIDs) == 1,
              "With liga and ss04 disabled, default calt must still emit the correct selected pair.")
        let expectedMarkCount = text.unicodeScalars.filter { (0x07A6...0x07B0).contains(Int($0.value)) }.count
        check(key + ".fili_count_preserved", markCount(automatic) == expectedMarkCount
              && markCount(disabled) == expectedMarkCount,
              "Joining preserves the typed fili, including above/below combinations, and does not invent vowels in a bare pair.")
        let secondName = "uni" + String(pair.suffix(4))
        let originalBaseNames = Set(["uni0789", "uni0789.hand", secondName, secondName + ".hand"])
        check(key + ".disabled_retains_two_original_bases", disabled.glyphs.filter {
            $0.name.map { originalBaseNames.contains($0) } ?? false
        }.count == 2, "The off-control must contain the two original bases, not a missing glyph or substitute font.")
        if name == "meemu_noonu_above" || name == "meemu_alifu_mixed"
            || name == "meemu_gaafu_mixed" || name == "meemu_haa_above" {
            let oldJoin = captureJoined(key + ".previous071_ss04", text, legacyExplicit)
            check(key + ".previous_ss04_control_is_active", oldJoin.glyphs.filter {
                $0.name?.hasPrefix("conn.lig." + pair + ".") == true
            }.count == 1, "The previous 0.710 comparison must itself contain a real ligature.")
            proof.append(("Previous 0.710 joined drawing - " + name, oldJoin))
            proof.append(("Separate 0.800 default - identical input", regular))
            proof.append(("Akuru Luma 0.800 untouched default - identical input", automatic))
        }
    }

    // Every typed fili combination must retain both marks on the native default route.
    for (second, pair) in [(0x0782, "0789_0782"), (0x0787, "0789_0787"),
                           (0x078E, "0789_078E"), (0x0780, "0789_0780")] {
        let expectedIDs = Set(namesByPair[pair]!.compactMap { joinedIDs[$0] }.filter { $0 != 0 })
        for firstMark in 0x07A6...0x07B0 {
            for secondMark in 0x07A6...0x07B0 {
                let text = [0x0789, firstMark, second, secondMark].map {
                    String(UnicodeScalar($0)!)
                }.joined()
                let key = String(format: "joined080.all_fili.%@.%04X.%04X", pair, firstMark, secondMark)
                let automatic = captureJoined(key, text, joinedDefault)
                check(key + ".one_correct_ligature", joinCount(automatic, expectedIDs) == 1,
                      "Every fully marked supported pair must produce its own concrete ligature.")
                check(key + ".two_typed_fili", markCount(automatic) == 2,
                      "Both typed fili must survive the native default substitution.")
            }
        }
    }

    let separators: [(String, String)] = [
        ("space", " "), ("nbsp", "\u{00A0}"), ("period", "."),
        ("latin_comma", ","), ("arabic_comma", "،"), ("zwnj", "\u{200C}")
    ]
    for (name, separator) in separators {
        let text = "މި" + separator + "ނި"
        let key = "joined080.boundary." + name
        let automatic = captureJoined(key + ".default", text, joinedDefault)
        let regular = captureJoined(key + ".regular_default", text, referenceDefault)
        check(key + ".blocks_cross_boundary_join", joinCount(automatic, joinedIDSet) == 0,
              "A \(name) between bases must prevent the selected-pair join.")
        check(key + ".same_as_regular", sameNamedGlyphGeometry(automatic, regular,
              leftFont: joined, rightFont: reference),
              "A blocked pair must retain the regular font's original bases, fili and spacing.")
    }
    let unchanged: [(String, String)] = [
        ("unlisted_pair", "މަތަ"),
        ("unsupported_bare_words", "ވދނ ސލމ"),
        ("unrelated_complete_words", "ދިވެހި ރާއްޖެ."),
        ("following_control_guard", "މަނަ\u{200C}")
    ]
    for (name, text) in unchanged {
        let key = "joined080.unchanged." + name
        let automatic = captureJoined(key + ".default", text, joinedDefault)
        let regular = captureJoined(key + ".regular_default", text, referenceDefault)
        check(key + ".no_join", joinCount(automatic, joinedIDSet) == 0,
              "Unlisted or guarded input must not acquire a selected-pair ligature.")
        check(key + ".same_as_regular", sameNamedGlyphGeometry(automatic, regular,
              leftFont: joined, rightFont: reference),
              "The Joined profile must leave this input's glyph names, positions and advances unchanged.")
    }
    let passage = "މިނި މައި މަގު މަހަ."
    let passageDefault = captureJoined("joined080.passage.default", passage, joinedDefault)
    let passageReference = captureJoined("joined080.passage.regular_ss04", passage, referenceExplicit)
    check("joined080.passage.four_separate_joins", joinCount(passageDefault, joinedIDSet) == 4,
          "All four selected pairs must work in separate words followed by sentence punctuation.")
    check("joined080.passage.same_as_regular_ss04", sameNamedGlyphGeometry(passageDefault, passageReference,
          leftFont: joined, rightFont: reference),
          "Word spacing and component marks in the short passage must match explicit activation of the same new forms.")
    proof.append(("Joined 0.800 untouched default - four separate marked words", passageDefault))
    report["joined_input_policy"] = "Original strings are passed directly to NSAttributedString. Exact input codepoints and native source indices are in each shape record. No application-side text replacement is performed. Editing and clipboard round trips are not tested."
    return proof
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

    let joinedProofRows = try runJoinedChecks(options, baseline: normal)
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
        try saveProof(proofRows, to: outputURL.appendingPathComponent("native-coretext-v080.png"), passed: corePassed)
        report["proof_png"] = "native-coretext-v080.png"
        check("native_proof_written", true, "The PNG contains actual Core Text CTLine rendering from this run.")
    } catch {
        check("native_proof_written", false, String(describing: error))
    }
    if !joinedProofRows.isEmpty {
        do {
            try saveProof(joinedProofRows,
                          to: outputURL.appendingPathComponent("native-coretext-v080-joined.png"),
                          passed: corePassed,
                          title: "Akuru Luma 0.800 Joined - native Core Text proof")
            report["joined_proof_png"] = "native-coretext-v080-joined.png"
            check("joined_native_proof_written", true,
                  "The Joined comparison contains actual CTLine rendering from untouched default fonts in this run.")
        } catch {
            check("joined_native_proof_written", false, String(describing: error))
        }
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
    try data.write(to: outputURL.appendingPathComponent("native-coretext-v080.json"), options: .atomic)
    let summary: [String: Any] = [
        "passed": passed, "engine": "Apple Core Text", "pages_gui_tested": false,
        "joined_profile_tested": report["joined_profile_tested"] as? Bool ?? false,
        "assertion_count": assertions.count,
        "failed_assertions": failures.map { $0["name"] as? String ?? "<unnamed>" },
        "report": "native-coretext-v080.json"
    ]
    let summaryData = try JSONSerialization.data(withJSONObject: summary, options: [.sortedKeys, .withoutEscapingSlashes])
    print(String(decoding: summaryData, as: UTF8.self))
    exitCode = passed ? 0 : 1
} catch {
    fputs("Could not write native Core Text report: \(error.localizedDescription)\n", stderr)
}
exit(exitCode)
