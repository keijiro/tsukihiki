Shader "Hidden/Tsukihiki/Tide"
{
HLSLINCLUDE

#include "UnityCG.cginc"

sampler2D _From, _To, _Lettering;
float4 _FromRect, _ToRect;
float4 _FromWater, _ToWater;
float _Mix, _Seconds, _Dark, _Paper;

void VertPainting(float4 position : POSITION, float2 uv : TEXCOORD0,
                  out float4 clip : SV_Position, out float2 texCoord : TEXCOORD0)
{
    clip = UnityObjectToClipPos(position);
    texCoord = uv;
}

float3 Hash(float2 p)
{
    float3 q = frac(p.xyx * float3(.1031, .1030, .0973));
    q += dot(q, q.yxz + 33.33);
    return frac((q.xxy + q.yzz) * q.zyx);
}

float Wash(float2 p)
{
    float2 c = floor(p);
    float2 f = smoothstep(0, 1, frac(p));
    float a = lerp(Hash(c).x, Hash(c + float2(1, 0)).x, f.x);
    float b = lerp(Hash(c + float2(0, 1)).x, Hash(c + 1).x, f.x);
    return lerp(a, b, f.y);
}

// Glints on a horizontal patch of sea. Short ripples travel more slowly
// than long waves (deep water dispersion), and compress at the horizon.
float Glints(float2 uv, float height)
{
    float h = height - uv.y;
    float2 p = float2((uv.x - .5) * 4, 3) / max(.13, h + .10);
    float3 phase = float3(dot(p, float2(.26, 1.8)), dot(p, float2(-.54, 3.6)),
                          dot(p, float2(.8, 5.1))) - _Seconds * float3(2.1, 2.98, 3.55);
    float slope = dot(cos(phase), float3(.46, .30, .24));
    float ridge = smoothstep(.80, .98, slope);
    return ridge * smoothstep(0, .06, h) * (1 - smoothstep(.3, 1, fwidth(phase.z)));
}

// All particles use film time. Seeking back to a note also puts the
// individual bubbles and grains of spray back in the same place.
float Bubbles(float2 p, float scale, float speed)
{
    p.y -= _Seconds * speed;
    p.x += .019 * sin(5 * p.y + _Seconds * 1.2);
    float2 cell = p * scale;
    float3 seed = Hash(floor(cell));
    float2 d = frac(cell) - .5 - (seed.xy - .5) * .63;
    d.x += .063 * sin(_Seconds * 2 + seed.y * 53);
    float r = (.01 + .061 * seed.z * seed.z);
    float edge = length(d);
    float rim = 1 - smoothstep(.002, .012, abs(edge - r));
    float dotLight = 1 - smoothstep(0, .016, length(d - r * float2(-.45, .52)));
    return (.43 * rim + dotLight) * (.1 + .9 * seed.z);
}

float Spray(float2 p, float size, float speed)
{
    // Ballistic arcs. Cell IDs travel with the wind; each particle
    // starts and lands fully transparent, even across a cut.
    p.x -= _Seconds * speed * .071;
    float2 cell = p * size;
    float3 seed = Hash(floor(cell));
    float t = frac(_Seconds * speed * (.47 + .34 * seed.x) + seed.z);
    float2 d = frac(cell) - float2(.15 + .70 * seed.x, .13 + t * (1 - t) * (1 + 1.8 * seed.y));
    float radius = .011 + .032 * seed.y * seed.y;
    return (1 - smoothstep(.35 * radius, radius, length(d))) * sin(3.14159 * t) * seed.z;
}

float3 Print(sampler2D plate, float2 uv, float4 water)
{
    float3 color = tex2D(plate, uv).rgb;
    float t = _Seconds;
    float2 p = uv * float2(16.0 / 9, 1);
    float3 light = float3(1, .83, .51);
    float sea = water.x;
    float spray = water.y;
    float depth = water.z;

    // The light runs up the red fibres at the tempo of the guitar.
    float cinnabar = smoothstep(.13, .38, color.r - 1.65 * color.g);
    float beat = (t - .60) * (134.0 / 60);
    float streak = pow(saturate(.5 + .5 * cos(12 * uv.x + 9 * uv.y - beat * 3.14159)), 6);
    color += cinnabar * streak * float3(.33, .077, .018);

    float ripple = Glints(uv, sea);
    float waterInk = smoothstep(.01, .11, color.b + color.g) * (1 - cinnabar);
    // From above, trace the vortex in the direction of the cut lines.
    if (water.w > 0)
    {
        float2 d = p - float2(.36, .50);
        float angle = atan2(d.y, d.x);
        float phase = 3 * angle - 18 * log(.03 + length(d)) + 2.8 * t;
        ripple = pow(saturate(cos(phase)), 9) * smoothstep(.01, .18, color.g);
    }
    else
    {
        ripple *= smoothstep(.22, .72, Wash(p * float2(30, 72) + float2(t, 0)));
    }
    float gleam = .046 + .24 * color.g;
    color += light * ripple * gleam * waterInk;
    if (spray > 0)
    {
        float fleck = Spray(p, 13, 1.18) + Spray(p, 6.6, 1.72);
        float air = 1 - smoothstep(.14, .65, uv.y - sea);
        color = lerp(color, light, saturate(air * fleck * spray));
    }
    if (depth > 0)
    {
        float beam = p.x + p.y * .38 + .03 * sin(p.y * 6 - t);
        float shafts = Wash(float2(beam * 8 + t * .34, t * .23)) *
                       Wash(float2(beam * 37 - t * .62, t * .44));
        float mote = Bubbles(p, 7, .039) + Bubbles(p, 2.6, .068) * .51;
        color += float3(.32, .91, .96) * depth *
                 (shafts * uv.y * uv.y * (.09 + color.g * .47) + .44 * mote);
    }
    return color;
}

float4 FragPainting(float4 position : SV_Position, float2 uv : TEXCOORD0) : SV_Target
{
    float2 p = uv * float2(16.0 / 9, 1);
    float3 color = Print(_From, uv * _FromRect.xy + _FromRect.zw, _FromWater);
    if (_Mix > 0)
    {
        // The incoming print spreads across the sheet in broken,
        // concentric lines, like a ripple on the surface of the inlet.
        float radius = length(p - float2(1.32, .32));
        float grain = Wash(p * 11) * .09 + Wash(p * 54) * .036;
        float edge = _Mix * 2.05 - radius - .27 + grain;
        float blend = smoothstep(-.11, .14, edge);
        float3 next = Print(_To, uv * _ToRect.xy + _ToRect.zw, _ToWater);
        color = lerp(color, next, blend);
        float rings = 1 - smoothstep(.0, .14, abs(edge));
        color += rings * .027 * (1 + sin(edge * 230)) * float3(.8, .65, .42);
    }

    color = lerp(color, float3(.0007, .002, .008), _Dark);
    color = lerp(color, float3(1, .868, .66), _Paper);
    return float4(color, 1);
}

void VertType(float4 position : POSITION, float2 uv : TEXCOORD0, float4 color : COLOR,
              out float4 clip : SV_Position, out float2 texCoord : TEXCOORD0, out float4 ink : COLOR)
{
    clip = UnityObjectToClipPos(position);
    texCoord = uv;
    ink = float4(GammaToLinearSpace(color.rgb), color.a);
}

float4 FragType(float4 position : SV_Position, float2 uv : TEXCOORD0, float4 ink : COLOR) : SV_Target
{
    float a = tex2D(_Lettering, uv).r;
    // Give the hairline strokes enough weight to survive the downsample
    // and the final chroma subsampling of the video.
    return float4(ink.rgb, smoothstep(.015, .72, a) * ink.a);
}

ENDHLSL

    SubShader
    {
        Cull Off ZTest Always ZWrite Off

        Pass
        {
            Name "Painting"
            HLSLPROGRAM
            #pragma vertex VertPainting
            #pragma fragment FragPainting
            ENDHLSL
        }

        Pass
        {
            Name "Lettering"
            Blend SrcAlpha OneMinusSrcAlpha
            ColorMask RGB
            HLSLPROGRAM
            #pragma vertex VertType
            #pragma fragment FragType
            ENDHLSL
        }
    }
}
