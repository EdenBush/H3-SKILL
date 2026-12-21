# 媒介质感光谱：2D 到实拍的定位与纠偏

这份文件解决一个高频问题：用户说"要质感"，但"质感"不是一种，而是一整条从纯 2D 到实拍的光谱。选错档位，出图就会"对味"全无。

**第一原则：先定媒介，再定风格词。** STYLE LOCK 的第一个词组必须是媒介，其余光影、胶片、锐度都是后加。一个画面只站一个主档位，不要跨档拼接。

---

## 一、六档光谱总览

从左到右，越往右越像真实摄影，越往左越像画。相邻档位最容易互相污染。

| 档位 | 媒介关键词 | 用户信号词 | 最容易串到的相邻档 |
|---|---|---|---|
| M1 纯 2D 平涂 | anime illustration, cel shading, clean line art | 二次元、P站、平涂、动漫感 | 往 M2 串（加了厚涂词就变 3D） |
| M2 2.5D 厚涂 CG | painterly thick-painting, visible brushstrokes, 2.5D CG | 厚涂、油画笔触、板绘、画出来的 | 往 M5 串（写实肤质词会跨到真人） |
| M3 干净板绘 CG | clean digital brushwork, crisp color blocking, smooth transitions | 干净板绘、笔触干净、电脑绘画、数位板绘 | 往 M2 串（impasto 会带脏） |
| M4 3D 游戏渲染 | 3D game engine rendering, Unreal Engine 5, high-poly model | 3D建模、游戏渲染、UE5、手办、建模质感 | 往 M6 串（加了胶片词变电影剧照） |
| M5 实拍精修 | cosplay photography retouching, commercial retouching | 实拍、棚拍、真实感、商业精修、高P | 往 M2 串（painterly 词会变画） |
| M6 电影胶片做旧 | cinematic film still, vintage 35mm film | 电影感、胶片、做旧、氛围、故事感 | 往 M4 串（3D 词会变渲染图） |

定位规则：
- 用户说具体画风词，直接对号入座。
- 用户只说"要质感/高级"且没给方向，默认 M6（本技能主战场）。
- 用户说"写实与 CG 融合""像实拍但经过 CG 后期"，用 M5 打底 + M2/M3 的后期质，见下节融合档。

---

## 二、每档的写法

### M1 纯 2D 平涂

适用：用户明确要二次元、P站、平涂、动漫截图感。

```text
STYLE LOCK: High-quality anime illustration, Pixiv trending aesthetic, clean ink linework with soft painterly shading, cel-shaded colors, vibrant palette, dynamic perspective, cinematic anime lighting, ultra-sharp focus.
```

- 皮肤：`glossy and translucent wet skin`、`clean flat color blocks`
- 发：`clean ink linework`、`flat anime strands`
- 槽位必写：`ignore its photorealistic skin texture and 3D rendering`（防止写实词把平涂带跑）
- 避坑：绝不写 `subsurface scattering`、`impasto`、`realistic skin micro-texture`，会把平涂推成 2.5D 或真人。

### M2 2.5D 厚涂 CG

适用：用户要厚涂、油画笔触、板绘、"画出来的质感"、有详有略的画法。

```text
STYLE LOCK: Semi-realistic 2.5D CG illustration, master-level painterly thick-painting retouching, visible artistic brushstrokes, glossy CG skin, cinematic illustration lighting, soft blended edges, beautiful color layering, ultra-high definition.
```

- 皮肤：`smooth, translucent texture of a high-end CG painting with soft artistic blending`、`velvety matte skin`
- 发：`glossy painted clumps of strands with visible artistic brushstrokes`
- 背景：`stylized into a painterly bokeh, blending soft brushstrokes`
- 避坑：`impasto` 和 `oil painting` 会带来杂色和刮刀痕迹，如果用户嫌脏就转 M3。

### M3 干净板绘 CG

适用：用户说"笔触脏，要干净点，但保持板绘/电脑绘画那种很干净的感觉"。

```text
STYLE LOCK: Masterpiece digital painting, semi-realistic 2.5D illustration, clean digital brushwork, crisp color blocking, smooth color transitions, expressive yet neat painterly strokes, velvety matte skin, cinematic volumetric lighting, ultra-high definition.
```

- 皮肤：`exceptionally smooth and luminous skin, with clean soft color gradients and zero muddy textures, appearing like flawless velvet`
- 高光：`sharp, precise highlights painted only on the tip of the nose and lips`
- 眼：`crystal clear with sharp, neat digital catchlights`
- 背景：`clean digital bokeh, no muddy textures`
- **脏→干净词汇替换表**（用户轮72/73验证）：

| 废弃（脏） | 替换为（干净） |
|---|---|
| `heavy impasto brushstrokes` | `clean digital brushwork` |
| `visible painterly brushstrokes` | `expressive yet neat painterly strokes` |
| `oil-painting strokes` | `crisp color blocking` |
| `textured digital brushstrokes` | `smooth color transitions` |
| `muddy`, `color layering` 堆叠 | `zero muddy textures` |

### M4 3D 游戏渲染

适用：用户要"守望先锋那种 3D 建模质感""UE5""二次元3D渲染背景""联名皮肤"。

```text
STYLE LOCK: Overwatch 3D game engine rendering style, high-poly 3D character model, Unreal Engine 5 aesthetic, cinematic lighting, hyper-detailed textures, realistic fabric and leather materials, absolutely avoiding any plastic or toy-like appearance.
```

- 皮肤/材质：`ultra-high 3D game model quality`、`realistic fabric and leather materials`
- 槽位隔离：多图时明确写 `ignore the other character's original art style; only take its design and color scheme`，防止 B 图画风污染 A 图媒介。
- 背景：`anime 3D rendered background aesthetic, clean 3D CG textures, fluffy volumetric clouds`
- 避坑：不要加 `vintage 35mm film`、`heavy film grain`，会把渲染图拉成 M6 电影剧照。

### M5 实拍精修

适用：用户要"COSPLAY棚拍质感""真实感""商业人像精修""高P但保留皮肤纹理"。

```text
STYLE LOCK: Hyper-realistic 2.5D CG photography, high-end commercial cosplay retouching, extreme material realism, pristine visual quality, cinematic volumetric lighting, ultra-sharp focus, subtle film grain, ultra-high definition.
```

- 皮肤：`retains ultra-detailed real human micro-textures (fine pores and subtle natural subsurface scattering), but flawless, matte, and completely free of oily shine`
- 后期：`high-end commercial cosplay retouching` 赋予 CG 级完美光影，不靠笔触
- 修脸细则：`磨皮美白但保留皮肤纹理`、`提通透`、`去油光和眼镜光斑`、`轻鼻梁阴影和苹果肌高光`、`提亮眼白和瞳孔光泽`、`F1.2 大虚化`、`压暗背景`、`保证拍摄角度一致`
- 避坑：`painterly`、`brushstrokes`、`flat` 会把实拍拉成 M2 或 M1。

### M6 电影胶片做旧

适用：用户要"电影感、胶片、做旧、故事感、氛围感、高ISO、噪点、失焦"。这是本技能默认档。

```text
STYLE LOCK: Cinematic film still, vintage 35mm film photography, [光影结构], heavy film grain, noticeable halation, light leaks, heavy vignetting, desaturated color grading, chromatic aberration, ultra-sharp focus on facial features.
```

完整预设见 `style-lock-presets.md`。画质做旧质量词见 `material-light-film.md` 第七节。

---

## 三、融合档：写实与 CG 的融合

用户轮94明确要："极度写实与 2.5D CG 的融合，看起来像超高清的 Cosplay 实拍照片，但又明显经过了 CG 级别的后期处理（皮肤、毛发、材质）。"

写法：M5 打底（摄影真实感），M2/M3 只做后期质，不画笔触。

```text
STYLE LOCK: Hyper-realistic 2.5D CG illustration, high-end cosplay photography retouching, [可选 painterly thick-painting aesthetic], clean and vivid color palette, subsurface scattering, subtle cinematic film grain, ultra-sharp focus on facial features, chromatic aberration.
```

- 关键：皮肤仍写 `subsurface scattering` 和真实微纹理，毛发写 `glossy painted clumps of strands`，材质写 `realistic leather grain and glossy highlights`。
- 这三件套叫"防假三件套"：`ultra-sharp focus on facial features` + `subtle cinematic film grain` + `chromatic aberration`，专门洗掉手机拍照感。

---

## 四、质感纠偏总表

用户历史里反复出现"过头了"的反馈，按症状直接换词：

| 症状 | 用户原话 | 根因 | 纠偏动作 |
|---|---|---|---|
| 画风跑成平面 | "变成图2的二次元平涂质感，失去厚涂光影" | 少了厚涂词 | M2 加强 `painterly thick-painting`、`matte black bodysuit` 布料质感 |
| 太写实 | "太写实了，二次元一点" | 写实肤质词过多 | 转 M1，删 impasto 和写实肤质，用 `clean linework` |
| 滑向 3D 光滑 CG | "太油腻，笔触脏" | clean/flawless 堆太多 | 转 M3，保留笔触痕迹但换干净笔触词 |
| 完全硅胶娃娃 | "太假了，完全变成硅胶娃娃" | silicone/resin 词过量 | 转 M5/M2，改 `painterly`、`semi-realistic`、真人微纹理 |
| 失去绘画痕迹 | "CG很CG，但没有厚涂的感觉" | 板绘词太干净 | 转 M2，加 `visible artistic brushstrokes` |
| 像真人摄影缺画意 | "再板绘CG一点，材质保留但有绘画痕迹" | 后期不够 | M5 打底 + M2 后期，加 `painterly color blocks` |
| 没有实拍味道 | "没有原图味道，希望有点实拍感觉" | 全 CG 化 | 转 M5，加 `high-end photography retouching`、`real human micro-textures` |
| 太梦幻 | "不想太梦幻，做旧做质感" | high-key 和星尘 | 转 M6，删 high-key，加做旧、侧光、低饱和 |
| 太土 | "不要霓虹，太土" | 霓虹光 | 换单一冷白主光、深阴影、哑光战术皮、雨夜 |
| 恐怖谷大脸 | "不要削骨，不要恐怖谷式的夸张大眼" | 过度改脸 | 保留 `natural roundness` 和笑容，只收下颌和鼻梁 |

---

## 五、套用顺序

写任何一条 Cos 提示词，先跑这四步：

1. 读用户信号词 → 定 M1–M6 中的一档（或 M5+M2 融合）。
2. 从本节复制对应 STYLE LOCK 模板，按主题替换光影结构那一段。
3. 皮肤、发、材质三处按档位写，不要跨档混词。
4. 对照第四节纠偏表，确认没有踩用户否决过的过头质感。
