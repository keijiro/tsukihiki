import AppKit

// The atlas makes playback independent of locally installed fonts. The
// top nine rows hold the score, the bottom half the title and credits.
let folder = URL(fileURLWithPath: "Assets/Film")
let lyrics = try String(contentsOf: folder.appendingPathComponent("Lyrics.txt"), encoding: .utf8)
let glyphs = Set(lyrics.filter { $0.isLetter || $0 == "ー" }).sorted()
precondition(glyphs.count <= 18 * 9)
let side = 2048
let ctx = CGContext(data: nil, width: side, height: side, bitsPerComponent: 8, bytesPerRow: side,
                    space: CGColorSpaceCreateDeviceGray(), bitmapInfo: CGImageAlphaInfo.none.rawValue)!
ctx.setFillColor(gray: 0, alpha: 1)
ctx.fill(CGRect(x: 0, y: 0, width: side, height: side))
ctx.setFillColor(gray: 1, alpha: 1)

func printLine(_ text: String, _ font: String, _ size: CGFloat, _ kern: CGFloat,
               _ x: CGFloat, _ y: CGFloat, _ width: CGFloat, _ height: CGFloat = 128) {
    let attributes: [NSAttributedString.Key: Any] = [
        .font: NSFont(name: font, size: size)!, .kern: kern, .foregroundColor: NSColor.white
    ]
    let line = CTLineCreateWithAttributedString(NSAttributedString(string: text, attributes: attributes))
    let bounds = CTLineGetBoundsWithOptions(line, [.useGlyphPathBounds])
    precondition(bounds.width < width && bounds.height < height, text)
    ctx.textPosition = CGPoint(x: x - bounds.midX, y: 2048 - y - bounds.midY)
    CTLineDraw(line, ctx)
}

for (index, c) in glyphs.enumerated() {
    printLine(String(c), "HiraMinProN-W6", 88, 0, CGFloat(index % 18 * 112 + 56),
              CGFloat(index / 18 * 112 + 56), 112, 112)
}

for (index, c) in "月曳き".enumerated() {
    printLine(String(c), "HiraMinProN-W3", 220, 0, CGFloat(index * 256 + 128), 1152, 256, 256)
}
printLine("TSUKIHIKI", "Baskerville", 80, 25, 1320, 1152, 960)

// The moon's track across the tide. Extend the arcs to either side so
// the mark can also sit by itself over the last line of credits.
ctx.saveGState()
ctx.translateBy(x: 1024, y: 2048 - 1344)
ctx.setStrokeColor(gray: 1, alpha: 1)
ctx.setLineWidth(3)
ctx.setLineCap(.round)
ctx.strokeEllipse(in: CGRect(x: -41, y: -36, width: 82, height: 82))
for i in 0...3 {
    let y = CGFloat(-10 - i * 11)
    let dx = CGFloat(180 - i * 36)
    ctx.move(to: CGPoint(x: -dx, y: y))
    ctx.addCurve(to: CGPoint(x: dx, y: y), control1: CGPoint(x: -32, y: y + 15),
                 control2: CGPoint(x: 32, y: y - 15))
    ctx.strokePath()
}
ctx.restoreGState()

for (i, name) in ["四国めたん", "春日部つむぎ", "雨晴はう", "九州そら"].enumerated() {
    printLine("VOICEVOX:" + name, "HiraMinProN-W3", 82, 4, 1024, CGFloat(1472 + i * 128), 1408)
}
printLine("Composed & Produced by Claude Opus 5.6", "Baskerville", 78, 2, 1024, 1984, 1920)
let file = NSBitmapImageRep(cgImage: ctx.makeImage()!)
try file.representation(using: .png, properties: [:])!.write(to: folder.appendingPathComponent("Lettering.png"))
try String(glyphs).write(to: folder.appendingPathComponent("Alphabet.txt"), atomically: true, encoding: .utf8)
