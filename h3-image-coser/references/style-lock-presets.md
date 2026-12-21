# STYLE LOCK 预设库

STYLE LOCK 是全局画风锁，放在提示词最前，独立一行。它决定成品是“什么媒介、什么胶片、什么画质”，不负责讲角色和场景。

选型规则：

1. 默认选“电影做旧”系（港风、哥特、动作、史诗、中式恐怖、旧胶片）。
2. 用户要清新、甜、元气时选“日系复古未来”或“2.5D CG”。
3. 用户说“不要霓虹、太土”“不要太梦幻”时，直接换到克制型预设，不要在原预设上叠词。
4. 一次只用一个预设，按需替换末尾 1–2 个词，不要拼接两个预设。

---

## 1. 港风暗黑志怪

适用：僵尸、符纸、旗袍、中式恐怖、义庄、旧香港鬼片。

```text
STYLE LOCK: Cinematic Hong Kong horror film still, vintage 35mm film photography, dark oriental gothic aesthetic, heavy film grain, noticeable film halation, heavy vignetting, chromatic aberration, ultra-sharp focus.
```

## 2. 暗黑哥特、圣堂

适用：修女、十字架、铁链、提灯、古堡、教堂。

```text
STYLE LOCK: Cinematic dark fantasy film still, vintage 35mm film photography, dramatic chiaroscuro lighting, heavy film grain, light halation, volumetric dust, desaturated color grading, ultra-sharp focus on facial features, high-end CG retouching.
```

## 3. 冷峻硬核动作

适用：特工、皮衣、刀、枪、雨夜、地下车库、废土。

```text
STYLE LOCK: Cinematic dark action movie still, gritty hyper-realism, 2.5D CG illustration, dramatic chiaroscuro lighting, cold hard key light, high contrast, desaturated color palette, heavy film grain, anamorphic lens flare, ultra-sharp focus.
```

## 4. 史诗历史

适用：骑士、王冠、盔甲、长剑、古战场、黄昏、宿命感。

```text
STYLE LOCK: Cinematic epic historical film still, vintage 35mm film photography, dark fantasy aesthetic, dramatic chiaroscuro lighting, heavy film grain, noticeable halation, desaturated color grading, ultra-sharp focus on facial features, high-end CG retouching.
```

## 5. 中式民俗恐怖

适用：纸扎、冥婚、老宅、白纸灯、破对联、纸钱、反差感。

```text
STYLE LOCK: Cinematic Chinese horror film still, vintage 35mm film photography, dark fantasy aesthetic, dramatic chiaroscuro lighting, heavy film grain, noticeable halation, desaturated color grading, heavy vignetting, ultra-sharp focus on facial features.
```

## 6. 旧胶片梦幻

适用：精灵、花、温室、薄纱、甜美人像；要“梦幻但做旧”，不要糖水片。

```text
STYLE LOCK: Cinematic vintage film photography, dreamy but melancholic atmosphere, 35mm film aesthetic, heavy film grain, noticeable halation, light leaks, desaturated color grading, natural skin texture, ultra-sharp focus.
```

## 7. 日系复古未来

适用：女仆、夏日街头、元气、二次元未来都市、复古动画电影。

```text
STYLE LOCK: Masterpiece digital painting, retro-futuristic anime film style, cinematic color grading, subtle film grain, slight film halation, light leaks, vintage texture, high-key lighting, ultra-sharp focus on facial features.
```

## 8. 2.5D CG 精修

适用：用户要“实拍转半写实 2.5D CG”“厚涂、板绘、干净质感”，不想要重度胶片做旧。

```text
STYLE LOCK: Hyper-realistic 2.5D CG illustration, high-end cosplay photography retouching, clean and vivid color palette, cinematic rim lighting, subsurface scattering, subtle film grain, chromatic aberration, ultra-sharp focus on facial features.
```

如果用户要更偏“厚涂板绘”，把 `cinematic rim lighting` 换成 `painterly thick-painting aesthetic, clean color blocking`；如果嫌脏，删掉 `impasto` 和 `oil painting`，用 `clean and vivid color palette` 与 `clean digital brushwork`（不要用 `textured digital brushstrokes`，会带回脏感）。

---

## 用户认证的两套神级公式（逐字收录）

这两套是用户在对话里亲手总结、并明确要求“从现在起严格执行”的规则。优先于本文件其它预设；用户提到“神级公式”“那套规则”“对味的那套”时直接用。

### 公式 A：赛博夜场高反差摄影质感（用户轮 98）

```text
STYLE LOCK: Hyper-realistic 2.5D CG illustration, high-end cosplay photography retouching, dual-tone neon rim lighting, subsurface scattering, ultra-sharp focus on facial features, subtle cinematic film grain, chromatic aberration, ultra-high definition.
```

四条硬规则，正文必须逐条落地：

1. 画面基础：必须包含 `Hyper-realistic 2.5D CG illustration` 和 `high-end cosplay photography retouching`。
2. 光影构建：强制 `dual-tone neon rim lighting`，让人物边缘有一条清晰亮边；必须有 `subsurface scattering` 保证皮肤透亮。
3. 材质刻画：不要只写衣服名字，必须写材质光泽，例如 `realistic leather grain and glossy highlights` 或 `sheer fabric tension`。
4. 摄影后期：结尾强制 `ultra-sharp focus on facial features` + `subtle cinematic film grain` + `chromatic aberration`。禁止“纯二次元”“平涂”“油画笔触”等词。

**适用边界**：用户轮 99 明确警告——阳光、草地、白月光、清新的图绝不能用这套。`dual-tone neon rim lighting` 会毁掉清新氛围，`chromatic aberration` 和 `film grain` 会把仙女变成戴摄像机的女特工。清新选题改用预设 7 或 6。

### 公式 B：厚涂 cos 修图（用户轮 120）

```text
STYLE LOCK: Hyper-realistic 2.5D CG illustration, high-end cosplay photography retouching, painterly thick-painting aesthetic, clean and vivid color palette, dual-tone neon rim lighting, subsurface scattering, subtle cinematic film grain, ultra-sharp focus on facial features, chromatic aberration.
```

四条硬规则：

1. 底图锚定：绝对禁止改变原图脸型（保留自然圆润感）、神态（特别是笑容）和构图。不削骨，不做恐怖谷式夸张大眼。
2. 材质替换：强制 `painterly thick-painting retouching`、`visible artistic brushstrokes`；发丝提炼成 `glossy painted clumps of strands`；皮肤是无瑕疵、带哑光过渡的 `translucent CG texture`。
3. 光影重打：摒弃原图平光，强制 `illustrative key light` + `strong rim light`，让面部结构用高光和阴影“画”出来。
4. 背景处理：风格化为 `painterly bokeh`，虚化并压暗，突出主体。

### 公式 A+B 融合（用户轮 121，用户评价“很神”）

用户要“既保留甜美笑容，又用双色轮廓光打出立体感，同时赋予发丝衣服板绘厚涂光泽，最后蒙一层电影胶片质感”时，直接用上面的“公式 B”整条，它已经是融合版。

---

## 9. 干净板绘 CG（用户轮 72/73）

适用：用户说“笔触脏，要干净点，但保持板绘、电脑绘画那种很干净的感觉”。

```text
STYLE LOCK: Masterpiece digital painting, semi-realistic 2.5D illustration, clean digital brushwork, crisp color blocking, smooth color transitions, expressive yet neat painterly strokes, velvety matte skin, cinematic volumetric lighting, ultra-high definition.
```

脏→干净的替换：`impasto` → `clean digital brushwork`；`visible painterly brushstrokes` → `expressive yet neat painterly strokes`；`oil-painting strokes` → `crisp color blocking`。完整对照见 `medium-spectrum.md` 第三节。

## 10. 3D 游戏渲染 / UE5（用户轮 116/117/142）

适用：游戏联名皮肤、3D 建模质感、二次元 3D 渲染背景、手办感但要避免塑料。

```text
STYLE LOCK: Overwatch 3D game engine rendering style, high-poly 3D character model, Unreal Engine 5 aesthetic, cinematic lighting, hyper-detailed textures, realistic fabric and leather materials, anime 3D rendered background aesthetic, absolutely avoiding any plastic or toy-like appearance.
```

多图联名时，槽位声明必须写 `ignore the other character's original art style; only take its design and color scheme`，防止联动角色画风污染主角的 3D 媒介。

## 11. BJD 硅胶娃娃（慎用，用户试过又否）

适用：只要用户明确说“硅胶娃娃”“BJD”“不像真人”“高P人偶感”才用。用户轮 26 否过“完全变成硅胶娃娃”，所以默认不用。

```text
STYLE LOCK: Hyper-realistic 2.5D CGI illustration, BJD silicone doll aesthetic, ultra-high resolution, cinematic studio lighting, macro photography detail, edge-to-edge clarity.
```

- 皮肤：`polished silicone texture`、`resin-like skin`、`powdery matte finish`，可加 `microscopic skin grain` 保留一点人味。
- 如果用户接着说“太假了”，立刻退到预设 8 或公式 B，删掉 `silicone`、`resin`、`doll`。

## 12. 韩系厚涂 / LOL 氛围（用户轮 96/168）

适用：韩系细腻厚涂、LOL 官方插画氛围、写实二次元插画。

```text
STYLE LOCK: High-end Korean game illustration, semi-realistic 2.5D CG, delicate painterly thick-painting, clean and vivid color palette, cinematic rim lighting, subsurface scattering, ultra-sharp focus on facial features, subtle film grain.
```

## 13. 汽水通透日系（用户轮 178）

适用：日系清新、汽水感、通透、要身材但不走暗黑胶片。

```text
STYLE LOCK: Refreshing Japanese anime illustration, clean and vivid color palette, translucent luminous skin, soft high-key lighting, sparkling soda-like highlights, subtle film grain, ultra-sharp focus on facial features.
```

---

## 调性替换速查

| 用户信号 | 动作 |
|---|---|
| 不要霓虹，太土 | 换到 3 或 2；正文写单一冷白光、深阴影、低饱和 |
| 不要太梦幻 | 换到 6；删掉 high-key 和星尘 |
| 要故事感、电影感 | 换到 1、2、4、5 或 6 |
| 要质感、做旧 | 换到 1、2、4、5 或 6 |
| 要干净板绘 | 换到 9 |
| 要日系清新、元气 | 换到 7 或 13 |
| 要中式恐怖 | 换到 5，另加“光鲜人物 vs 阴森环境”的反差 |
| 用户说“神级公式”“那套规则”“对味的那套” | 用公式 A 或 B；清新选题除外 |
| 要 3D 建模、游戏渲染、UE5、联名皮肤 | 换到 10 |
| 要厚涂、板绘、画出来的感觉 | 换到 2 或公式 B |
| 要实拍、棚拍、商业精修、高P | 换到 8 或 M5 写法 |
| 要硅胶娃娃、BJD、人偶感 | 换到 11，并在用户说“太假”时退出 |
| 要韩系、LOL 氛围 | 换到 12 |
| 要干净但保留板绘，笔触别脏 | 换到 9 |
