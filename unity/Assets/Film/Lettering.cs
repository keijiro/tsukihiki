using System;
using System.Globalization;
using System.Linq;
using UnityEngine;
using static Tsukihiki.Storyboard;

namespace Tsukihiki {

sealed class Lettering
{
    readonly struct Word
    {
        public readonly float Onset;
        public readonly string Text;

        public Word(string seconds, string text)
        {
            Onset = float.Parse(seconds, CultureInfo.InvariantCulture);
            Text = text;
        }
    }

    sealed class Page
    {
        public readonly Word[][] Lines;
        public readonly float Start;
        public float End;

        public Page(string text)
        {
            Start = float.Parse(text.Split(' ')[0], CultureInfo.InvariantCulture);
            Lines = text.Contains(' ') ? text.Split('/').Select(Parse).ToArray() : null;
        }

        static Word[] Parse(string line)
        {
            var fields = line.Split(' ', StringSplitOptions.RemoveEmptyEntries);
            return Enumerable.Range(0, fields.Length / 2)
                             .Select(i => new Word(fields[2*i], fields[2*i+1])).ToArray();
        }
    }

    readonly string _alphabet;
    readonly Page[] _pages;

    static readonly Color Ink = new Color32(10, 32, 54, 255);
    static readonly Color Pearl = new Color32(255, 239, 203, 255);
    static readonly Color Red = new Color32(180, 45, 21, 255);
    static readonly Color Gold = new Color32(255, 157, 87, 255);

    public Lettering(string alphabet, string lyrics)
    {
        _alphabet = alphabet;
        _pages = lyrics.Split(new[] { '\r', '\n' }, StringSplitOptions.RemoveEmptyEntries)
                       .Select(line => new Page(line)).ToArray();

        // A bare time on the cue sheet clears the page for an instrumental.
        for (var i = 1; i < _pages.Length; i++)
            _pages[i - 1].End = _pages[i].Start;
    }

    static void Stamp(Vector2 p, float u, float v, float w, float h, float scale,
                      Color color, float opacity)
    {
        if (opacity <= 0) return;
        var dx = w * scale / 2;
        var dy = h * scale / 2;
        var left = (u - w / 2) / 2048;
        var right = (u + w / 2) / 2048;
        var top = 1 - (v - h / 2) / 2048;
        var bottom = 1 - (v + h / 2) / 2048;
        color.a = opacity;
        GL.Color(color);
        GL.TexCoord2(left, top);
        GL.Vertex3(p.x - dx, p.y - dy, 0);
        GL.TexCoord2(right, top);
        GL.Vertex3(p.x + dx, p.y - dy, 0);
        GL.TexCoord2(right, bottom);
        GL.Vertex3(p.x + dx, p.y + dy, 0);
        GL.TexCoord2(left, bottom);
        GL.Vertex3(p.x - dx, p.y + dy, 0);
    }

    void Character(char c, Vector2 p, float size, Color color, float opacity)
    {
        var i = _alphabet.IndexOf(c);
        if (i < 0) throw new ArgumentException($"Missing glyph: {c}. Run Tools/Typeset.swift.");
        Stamp(p, i % 18 * 112 + 56, i / 18 * 112 + 56, 112, 112, size / 88, color, opacity);
    }

    static void Moon(Vector2 p, float scale, Color color, float opacity)
      => Stamp(p, 1024, 1344, 400, 128, scale, color, opacity);

    static void Title(Vector2 p, float time)
    {
        // Bring in the title on the three notes played by the moon.
        var a = Ease(14.55f, 13.22f, time);
        for (var i = 0; i < 3; i++)
        {
            var f = Ease(4.1f, 5.08f, time - .224f * i);
            var offset = new Vector2((i - 1) * 204, 26 * (1 - f));
            Stamp(p + offset, i * 256 + 128, 1152, 256, 256, i == 2 ? .62f : .75f, Pearl, a * f);
        }
        Moon(p + new Vector2(0, -159), .60f, Gold, a * Ease(4, 5.4f, time));
        Stamp(p + new Vector2(0, 159), 1320, 1152, 960, 128, .55f, Gold, a * Ease(5.25f, 6.45f, time));
    }

    static void Credits(Vector2 p, float time)
    {
        var a = Ease(281.25f, 279.55f, time);
        Moon(p + new Vector2(0, -214), .49f, Red, a * Ease(273, 274, time));
        for (var i = 0; i < 4; i++)
            Stamp(p + new Vector2(0, -121 + i * 71), 1024, 1472 + i * 128, 1408, 128, .49f,
                  Ink, a * Ease(273.1f, 274, time - i * .15f));
        Stamp(p + new Vector2(0, 204), 1024, 1984, 1920, 128, .51f, Red, a * Ease(274, 275, time));
    }

    void Lyrics(Shot shot, Page page, float time)
    {
        var vertical = shot.Vertical;
        var ink = shot.Day ? Ink : Pearl;
        var accent = shot.Day ? Red : Gold;
        var paired = page.Lines.Length == 2;
        var axis = vertical ? Vector2.up : Vector2.right;
        var center = shot.Text;
        // Each four-bar echo loses singers until only Sora remains.
        var echo = Mathf.Clamp(Mathf.FloorToInt((page.Start - 254.9f) / 7.164f), 0, 2);
        var next = ShotAt(page.End);
        var clear = page.End - (next.Start > shot.Start ? .32f * next.Dissolve : .09f);
        var fade = Ease(clear, Mathf.Max(clear - .43f, page.Lines[^1][^1].Onset + .34f), time);
        var call = page.Lines[0][0].Text == "せーの";
        if (call && time > 217) center = new Vector2(960, 540);

        for (var row = 0; row < page.Lines.Length; row++)
        {
            var words = page.Lines[row];
            var slots = .38f * (words.Length - 1);
            foreach (var word in words) slots += word.Text.Length;
            var step = Mathf.Min(paired ? 86 : 96, (vertical ? 635 : 652) / slots);
            step *= 1 - .13f * echo;
            var p = center - axis * (step * (slots - 1) / 2);
            if (paired)
                p += (row == 0 ? -1 : 1) * (vertical ? new Vector2(-64, 45) : new Vector2(34, 63));

            foreach (var word in words)
            {
                var pull = word.Text == "曳いて" || word.Text == "引いて";
                for (var i = 0; i < word.Text.Length; i++)
                {
                    var delay = call ? .061f : .042f;
                    var onset = word.Onset + delay * i;
                    // For the exposed last line, wait for the band to
                    // return before printing the negative ending.
                    if (word.Onset > 249 && word.Text == "離したくない")
                        onset = i < 4 ? word.Onset + i * .25f : 251.34f + (i - 4) * .42f;
                    var f = Ease(-.14f, call ? .11f : .24f, time - onset);
                    var at = p + new Vector2(0, (1 - f) * 14 + (fade - 1) * 6);
                    var size = step * (pull ? .88f : .77f);
                    var color = Color.Lerp(accent, ink, f * (pull ? .48f : 1));
                    Character(word.Text[i], at + new Vector2(1, 3), size, shot.Day ? Pearl : Ink, .65f * f * fade);
                    Character(word.Text[i], at, size, color, f * fade);
                    p += axis * step;
                }
                p += axis * (.38f * step);
            }
        }
    }

    public void Print(Material paint, Shot shot, float time)
    {
        GL.PushMatrix();
        GL.LoadPixelMatrix(0, 1920, 1080, 0);
        paint.SetPass(1);
        GL.Begin(GL.QUADS);
        if (time < 14.6f) Title(shot.Text, time);
        if (time >= 273) Credits(shot.Text, time);
        foreach (var page in _pages)
            if (page.Lines != null && time >= page.Start - .14f && time < page.End)
                Lyrics(ShotAt(page.Start), page, time);
        GL.End();
        GL.PopMatrix();
    }
}

} // namespace Tsukihiki
