# 材质、光影、胶片与面部词库

所有词都按“物理载体 + 可见状态”组织。写一个形容词，就要能回答它在画面里长什么样、怎么反光、怎么受力。

---

## 一、材质升维表

| 原物或缺陷 | 升级为 | 可用短语 |
|---|---|---|
| 廉价化纤、薄布 | 重磅真丝、丝绒、重工蕾丝 | `heavy, luxurious royal velvet` / `heavy vintage lace and thick silk` / `heavy silk with intricate embroidery` |
| 亮片塑料布 | 珠光面料、水晶纱 | `pristine, luminous pearlescent fabric` / `translucent crystalline fabric` |
| 塑料盔甲、玩具剑 | 战损锻钢、风化钢面 | `weathered forged steel with battle scratches` / `cold, weathered steel sheen` |
| 亮面塑料皮衣 | 哑光战术皮、湿感高定皮 | `matte tactical leather with realistic creases` / `wet-look mirror leather` |
| 塑料道具、假金属 | 珐琅、银器、生锈铁 | `gleaming enamel reflection` / `heavily rusted iron` |
| 普通纱、假薄纱 | 半透明透光薄纱 | `semi-transparent sheer fabric, showing delicate light refractions` |
| 普通袜子 | 半透明薄纱，自然透肤 | `semi-transparent sheer fabric` + `natural skin tone` + `slight fabric tension` |
| 毛躁假发 | 绘画发束、丝滑发束 | `glossy painted clumps of strands` / `silky, cascading painted clumps of strands` |
| 廉价羽毛 | 真实分层羽毛 | `realistic, layered feather textures` |
| 暗沉宝石 | 带内光的宝石 | `sharp metallic reflections, with the gem emitting a faint magical blue glow` |
| 皮革需要纹理感 | 真实皮革纹路 | `realistic leather grain and glossy highlights` |
| 薄纱需要张力 | 透光薄纱受力 | `sheer fabric tension` |
| 要 BJD 人偶感（慎用） | 抛光硅胶、树脂肌 | `polished silicone texture` / `resin-like skin` / `powdery matte finish`，可加 `microscopic skin grain` 保留人味 |
| 抹油、湿身高光 | 油光反射 | `heavily oiled, creating a highly reflective wet-look glossy sheen` |

原则：每个材质至少配一个物理后果，例如反光、受力、勒痕、褶皱、垂坠、透光、磨损、焦边。

BJD/硅胶是“试过又常被否”的质感。只在用户明确要人偶感时用；一旦用户说“太假了”“像硅胶娃娃”，立刻删掉 `silicone`、`resin`、`doll`，换成 `painterly`、`semi-realistic`、`real human micro-textures`，退到 2.5D 厚涂或实拍精修。

---

## 二、光型表

| 光型 | 英文 | 适用场景 |
|---|---|---|
| 唯一实际光源 | `sole light source` / `acting as the sole light source` | 提灯、符火、蜡烛、手机屏 |
| 明暗对照 | `dramatic chiaroscuro lighting` | 教堂、古宅、圣堂、悬疑 |
| 冷硬主光 | `cold hard key light` from upper left | 冷峻动作、杀手、雨夜 |
| 双色轮廓 | `dual-tone rim light` | 鬼火、血月、霓虹、仙侠 |
| 双色霓虹轮廓（用户公式 A/B） | `dual-tone neon rim lighting` | 赛博夜场、青绿+暖白高反差；人物边缘一条清晰亮边 |
| 插画主光 + 强轮廓（用户公式 B） | `illustrative key light` + `strong rim light` | 厚涂 cos 修图，用高光和阴影把面部结构“画”出来 |
| 黄金时刻 | `golden-hour rim light` | 史诗、古战场、黄昏 |
| 侧逆光 | `moody side light` / `cool-toned side light` | 旧胶片、梦幻、室内 |
| 冷蓝追光 + 暗黄环境 | `cold-blue spotlight from above` + `creepy dim yellow ambient light` | 中式恐怖、反差 |
| 顶光硬阴影 | `dramatic overhead hard light casting deep shadows` | 剧场感、女王、审判 |
| 体积光 | `volumetric light rays`、`floating dust motes` | 教堂、旧胶片、暗调 |

写光时至少写清三件事：方向、色温、明暗结果。

---

## 三、胶片与镜头包

### 默认做旧胶片

```text
vintage 35mm film photography, heavy film grain, noticeable halation, light leaks, heavy vignetting, desaturated color grading, chromatic aberration, ultra-sharp focus
```

### 轻胶片

```text
subtle film grain, slight film halation, chromatic aberration, ultra-sharp focus
```

### 镜头

| 需求 | 英文 |
|---|---|
| 浅景深 | `extreme shallow depth of field` |
| 奶油散景 | `creamy painterly bokeh` |
| 宽银幕光晕 | `anamorphic lens flare` |
| 轻微动态模糊 | `subtle motion blur` |
| 体积尘埃 | `volumetric dust` / `floating dust motes` |
| 低机位 POV | `extreme low-angle POV shot` |
| 手部失焦遮瑕 | `slightly out of focus to create a strong POV depth` |

### 背景收束

```text
The background is ..., heavily blurred into a painterly bokeh with ...
```

### 画质做旧质量词库

用户反复要“做旧、加质感、高ISO、质量差、氛围感”时，从下表取词。注意：这些词只加在胶片/画质层，不要写进皮肤材质，皮肤仍要干净。

| 用户需求 | 英文短语 |
|---|---|
| 胶片颗粒 | `heavy film grain` / `subtle cinematic film grain` |
| 高 ISO、质量差 | `high ISO noise` / `gritty low-fidelity texture` / `noticeable image noise` |
| 低像素噪点（用户轮 80） | `low-resolution pixel noise` / `lo-fi pixelated grain` |
| 失焦、虚焦 | `shallow depth of field` / `out-of-focus bokeh` / `slightly out of focus` |
| 动态模糊 | `subtle motion blur` / `dynamic motion blur` |
| 氛围感 | `atmospheric haze` / `volumetric dust` / `moody atmosphere` |
| 光晕漏光 | `halation` / `light leaks` |
| 暗角色差 | `heavy vignetting` / `chromatic aberration` |
| 褪色低饱和 | `desaturated color grading` / `faded colors` |
| 汽水通透（用户轮 178） | `translucent luminous skin` / `sparkling soda-like highlights` / `clean and vivid color palette` |

做旧组合示例：

```text
vintage 35mm film photography, heavy film grain, high ISO noise, subtle motion blur, chromatic aberration, heavy vignetting, desaturated color grading, atmospheric haze, ultra-sharp focus on facial features
```

“防假三件套”（用户公式 A，洗掉手机拍照感，必须同时出现）：

```text
ultra-sharp focus on facial features, subtle cinematic film grain, chromatic aberration
```

---

## 四、面部与头发

| 目标 | 英文 |
|---|---|
| 下颌线 | `slim V-shaped jawline` / `highly refined, slim jawline` |
| 鼻梁 | `delicate high nose bridge` |
| 皮肤 | `flawless pale skin` / `natural skin texture with a soft matte finish` / `velvety matte` |
| 真人微纹理（实拍精修） | `ultra-detailed real human micro-textures (fine pores and subtle natural subsurface scattering)` |
| 干净板绘肌（用户轮 73） | `exceptionally smooth and luminous skin, clean soft color gradients, zero muddy textures, like flawless velvet` |
| 厚涂 CG 肌 | `smooth translucent texture of a high-end CG painting with soft artistic blending` |
| 油光湿感 | `heavily oiled, highly reflective wet-look glossy sheen` |
| 通透 | `subsurface scattering` / `luminous, translucent skin` |
| 眼睛 | `glassy, watery catchlights` / `crisp catchlights` / `fiery catchlights` |
| 眼神 | `cold, lethal gaze` / `resolute yet melancholic gaze` / `slightly hollow, doll-like gaze` / `teasing, melancholic gaze` |
| 妆 | `striking red makeup` / `soft pink blush` / `clean, sharp eyeliner` |
| 头发 | `glossy painted clumps of strands` / `silky, cascading painted clumps` / `thick, luscious painted clumps` |

不要写“换一张更美的脸”。写“保留身份与骨相，精修哪些面部属性”。

---

## 五、正向改写表

| 不要写 | 改写成 |
|---|---|
| no crowd | `Exactly one person in the frame.` |
| no original background | 在槽位声明 `ignore ...`，正文写新场景 |
| no text | `every fabric surface is plain and unlettered` |
| no neon | `lit only by a single cold white key light, deep shadows, desaturated color palette` |
| no plastic | 写升级后的材质与磨损、反光 |
| no extra hands | `exactly two arms, two hands, ten fingers` |
| remove padding | 写 `the fabric follows the body's natural contour` + 具体剪裁与垂坠 |
| not too dreamy | 写 `desaturated color grading`、`moody side light`、`dim greenhouse`、`floating fireflies` |

说明：描述一个可见的确定状态时，可以用 `without`；但不能把它当作主要指令。例如 `bare shoulders, without any sleeve above the elbow` 是可见状态，而 `without glasses` 应改成 `her face is uncovered and her eyes are clearly visible`。

---

## 六、尺度与合规边界

- 不写露骨身体词，不写性行为。
- 身材与服装诉求只写：剪裁、布料张力、自然曲线、材质垂坠、光影贴体。
- 不把疑似未成年人性感化；遇到这类主体，只做风格化、电影感、材质升级，不做暴露或性化改造。
- 不改真人身份为另一个人；不生成违法内容。
