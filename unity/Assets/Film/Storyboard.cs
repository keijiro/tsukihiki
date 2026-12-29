using Unity.Scripting.LifecycleManagement;
using UnityEngine;

namespace Tsukihiki {

static class Storyboard
{
    public readonly struct Shot
    {
        public readonly string Name;
        public readonly float Start;
        public readonly Vector2 Text;
        public readonly bool Vertical;
        public readonly bool Day;
        public readonly float Dissolve;
        public readonly Vector4 Water;

        readonly Vector2 _anchor;
        readonly Vector2 _zoom;

        public Shot(string name, float start, float x, float y, bool vertical,
                    float dissolve, float ax, float ay, float from, float to,
                    float horizon, float spray, float depth = 0, bool day = false)
        {
            Name = name;
            Start = start;
            Text = new Vector2(x, y);
            Vertical = vertical;
            Day = day;
            Dissolve = dissolve;
            _anchor = new Vector2(ax, ay);
            _zoom = new Vector2(from, to);
            Water = new Vector4(horizon, spray, depth, name == "Whorl" ? 1 : 0);
        }

        public Vector4 Crop(Texture2D plate, float progress)
        {
            // Keep a little momentum through the cut. Otherwise a fast
            // succession of shots stops and starts on every other bar.
            var t = Mathf.Lerp(progress, Mathf.SmoothStep(0, 1, progress), .55f);
            var scale = 1 / Mathf.Lerp(_zoom.x, _zoom.y, t);
            var aspect = (float)plate.width / plate.height * 9 / 16;
            var sx = scale * Mathf.Min(1, 1 / aspect);
            var sy = scale * Mathf.Min(1, aspect);
            return new Vector4(sx, sy, (1 - sx) * _anchor.x, (1 - sy) * _anchor.y);
        }
    }

    // Type is positioned on a 1920 x 1080 page measured from the top.
    // Camera anchors and waterlines are measured from the foot of the print.
    [NoAutoStaticsCleanup]
    static readonly Shot[] Shots =
    {
        // Print      Cut        Text      Vertical Mix    Anchor    Magnification  Sea  Spray Depth
        new("Inlet",     0,       632, 411, false, 0,    .94f,.88f, 1,    1.14f, .30f,.12f),
        new("Shell",    14.928f,    0,   0, false, .8f,  .80f,.35f, 1.26f,1,     .93f,.30f),
        new("Inlet",    22.093f,  585, 414, false, .85f, .95f,.82f, 1.22f,1.03f, .30f,.15f),
        new("Grass",    29.262f, 1452, 370, false, .65f, .12f,.66f, 1,    1.12f, .25f,.32f),
        new("Pool",     36.420f, 1350, 527, true,  .82f, .21f,.35f, 1.14f,1,      1,  0,   .47f),
        new("Beacon",   43.582f,  489, 331, false, .68f, .96f,.83f, 1,    1.17f, .27f,.46f),
        new("Shell",    50.749f,  439, 526, true,  1.1f, .78f,.43f, 1,    1.14f, .85f,.21f),
        new("Pearl",    57.920f, 1420, 502, false, 1,    .26f,.47f, 1.12f,1,     0,   0),

        new("Pull",     65.081f,  509, 331, false, .22f, .84f,.87f, 1,    1.2f, .33f,.92f),
        new("Whorl",    72.245f, 1588, 528, true,  .48f, .20f,.50f, 1.15f,1,      1, .54f),
        new("Path",     79.410f,  493, 452, false, .35f, .76f,.56f, 1,    1.15f, .46f,.41f),
        new("Pull",     86.574f,  528, 336, false, .55f, .89f,.89f, 1.33f,1.04f,.36f,.81f),
        new("Spin",     93.734f,    0,   0, false, .32f, .14f,.15f, 1.28f,1,    .31f,1),

        new("Shoal",   100.898f, 1363, 537, false, .76f, .22f,.41f, 1,    1.21f, 0,   0,   .95f),
        new("Roofs",   115.227f,  484, 302, false, .78f, .35f,.24f, 1.11f,1,    .43f,.73f),
        new("Near",    129.559f, 1354, 305, false, .2f,  .79f,.75f, 1,    1.19f,.24f,.67f,0,true),
        new("Swallows",143.882f,  444, 369, false, .34f, .85f,.71f, 1.18f,1,    .31f,.71f),
        new("Roofs",   151.042f,  488, 315, false, .42f, .33f,.24f, 1,    1.18f,.41f,.92f),
        new("Spin",    158.212f,    0,   0, false, .21f, .84f,.89f, 1,    1.4f, .33f,1),
        new("Whorl",   165.376f,    0,   0, false, .35f, .19f,.50f, 1,    1.54f, 1, 1),

        new("Sounding",172.540f, 1367, 590, true,  1.5f, .12f,.35f, 1.20f,1,     0,   0,   1),
        new("Cord",    183.286f,  448, 534, true,  1.1f, .73f,.63f, 1,    1.15f, 0,   0,   .72f),
        new("Breath",  190.449f,  532, 513, false, 1.2f, .80f,.52f, 1,    1.25f, 0,   0,   .48f),
        new("Kelp",    201.198f, 1368, 510, false, 2,    .14f,.61f, 1.14f,1,     0,   0,   .63f),
        new("Cord",    208.361f,  446, 495, false, .9f,  .76f,.41f, 1.02f,1.31f, 0,   0,   .46f),

        new("Break",   219.107f, 1371, 450, false, .16f, .22f,.81f, 1,    1.22f,.26f,1),
        new("Flood",   233.438f,  471, 325, false, .54f, .21f,.51f, 1.21f,1,    .21f,.84f,0,true),
        new("Dawn",    247.761f,  574, 434, false, 1,    .79f,.54f, 1.29f,1,    .25f,0,   0,true)
    };

    public static float Ease(float a, float b, float t)
      => Mathf.SmoothStep(0, 1, Mathf.InverseLerp(a, b, t));

    static Vector4 Crop(Texture2D[] plates, int i, float t)
    {
        var end = i + 1 < Shots.Length ? Shots[i + 1].Start : 283.503f;
        return Shots[i].Crop(plates[i], Mathf.InverseLerp(Shots[i].Start, end, t));
    }

    public static Texture2D[] Order(Texture2D[] assets)
    {
        var plates = new Texture2D[Shots.Length];
        for (var i = 0; i < plates.Length; i++)
        {
            var name = Shots[i].Name;
            plates[i] = System.Array.Find(assets, p => p != null && p.name == name);
            if (plates[i] == null) throw new MissingReferenceException(name);
        }
        return plates;
    }

    static int IndexAt(float time)
    {
        var i = 0;
        while (i + 1 < Shots.Length && time >= Shots[i + 1].Start) i++;
        return i;
    }

    public static Shot ShotAt(float time) => Shots[IndexAt(time)];

    public static Shot Paint(Material material, Texture2D[] plates, float time)
    {
        var current = IndexAt(time);
        var i = current;
        if (i > 0 && time < Shots[i].Start + .32f * Shots[i].Dissolve) i--;
        var j = Mathf.Min(i + 1, Shots.Length - 1);
        var shot = Shots[j];
        var mix = i == j ? 0 : Ease(-.68f * shot.Dissolve, .32f * shot.Dissolve, time - shot.Start);
        material.SetTexture("_From", plates[i]);
        material.SetTexture("_To", plates[j]);
        material.SetVector("_FromRect", Crop(plates, i, time));
        material.SetVector("_ToRect", Crop(plates, j, time));
        material.SetVector("_FromWater", Shots[i].Water);
        material.SetVector("_ToWater", shot.Water);
        material.SetFloat("_Mix", mix);
        material.SetFloat("_Seconds", time);

        // On the last count-in only the voice remains. Later, lift the
        // ink off the paper until the whole band lands on "na" at 251.34.
        var dark = Ease(.74f, 0, time) + Ease(214.6f, 218, time) * Ease(219.16f, 219, time);
        var white = Ease(249.76f, 250.38f, time) * Ease(251.62f, 251.29f, time);
        material.SetFloat("_Dark", dark);
        material.SetFloat("_Paper", white + Ease(279, 283.15f, time));
        return Shots[current];
    }
}

} // namespace Tsukihiki
