---
name: h3-image-coser
description: 把 Cosplay 实拍、漫展照或写实人像重构成主题写真，并输出可直接粘贴给 H3 图片编辑模型的英文提示词。覆盖纯 2D 平涂、2.5D 厚涂 CG、干净板绘、3D 游戏渲染、实拍精修、电影胶片做旧六档媒介光谱，内置从 17 轮成功对话提炼的"先诊断再决策"七步推理链、用户认证的两套神级公式与质感纠偏表。沿用 H3 三段式保留合同与正向物理描述，特化加入读图三清单、媒介光谱定位、类型片定题、道具升格、材质升维、单主光、镜头语言与反差设计。当用户拿照片要求设计主题、换背景、加故事感、电影感、做旧胶片、修脸、升级服装材质、指定画风质感（二次元/厚涂/板绘/3D渲染/实拍/胶片）或做角色海报时使用。不用于视频时间轴。
agent_created: true
---

# H3-image-Coser

## 定位

输入：一到多张参考照片（Cosplay 实拍、漫展照或写实人像）加一句口语化需求。输出：一段可直接粘贴进 H3 图片编辑模型的英文提示词，外加一份简短中文方案。

本技能是 `h3-image-edit-prompt-rewriter` 的 Coser 特化版，保留 H3 的三段式结构、保留合同、正向描述和机械自检，并新增一条核心工作流：

> **保留人物，重写世界。** 人物身份、五官骨相、发型、服装设计、核心道具、姿势与表情是锚点；背景、光线、材质、色调、镜头和媒介质感是变量。

它写的是成品截帧的视觉事实，不是“把照片修漂亮”的指令。

**质感不是一种，是一整条光谱。** 从纯 2D 平涂到实拍精修有六档，选错档位就“不对味”。用户说“要质感”时，先定位媒介档位，再写风格词。六档与纠偏表见 `references/medium-spectrum.md`；用户亲手总结、评价“很神”的两套公式见 `references/style-lock-presets.md`。

## 一、沿用 H3 的三条地基

1. **否定没有独立分支**：所有约束写成可见的确定状态，不把 `no` / `without` 当主指令。
2. **保留是默认弱约束**：锚点逐项写进 `use ... only`，排除项逐项写进 `ignore ...`。
3. **完整描述只在变更范围内写厚**：完全保留后永不再描写；部分保留只写变了的属性。

正向改写示例：

| 想表达 | 写成 |
|---|---|
| 不要原背景或路人 | 槽位声明写 `ignore ...`，正文写新场景，并写 `Exactly one person in the frame` |
| 不要塑料感 | `weathered forged steel with battle scratches` |
| 不要霓虹 | `lit only by a single cold white key light, deep shadows, desaturated color palette` |
| 不要衣服上的字 | `every fabric surface is plain and unlettered` |
| 不要多余的手 | `exactly two arms, two hands, ten fingers` |

## 二、五块结构

在 H3 三段式前加两个全局块：

```text
STYLE LOCK: [类型片 film still] + [胶片或摄影介质] + [光影结构] + [胶片瑕疵或画质] + [锐度或后期].

Image 1 is a cosplay portrait reference: use the character's [锚点清单] and her exact pose [姿势和表情] only; ignore [原背景、原光线、原图缺陷].

The cosplayer in [服装] in <Picture 1> is <Subject 1>.
[The prop in <Picture 1> is <Subject 2>.]

The target image shows <Subject 1> transformed into a breathtaking [类型片] masterpiece, [一句故事或动作].
<Subject 1> is partially preserved; her identity, facial features, hairstyle, outfit design, and pose remain, while her skin, hair texture, clothing materials, the background, and the lighting are completely restructured.

[成品段：只写变更属性、新增内容、物理整合、计数锁。]
```

| 块 | 职责 |
|---|---|
| STYLE LOCK | 钉死成品媒介、胶片、光影与画质；一行写清，不用“高级”“电影感” |
| 槽位声明 | 逐张写 `Image N` 的取用与排除 |
| Part 1 | `The ... in <Picture 1> is <Subject 1>.` 自然语言定义 |
| Part 2 | `The target image` 开头概述；每个 Subject 独立一句关系 |
| Part 3 | 只写脸、发、材质、道具、背景、光、胶片等变更属性 |

### 关系句规则

只要换了背景、光线或材质，人物不能写 `is fully preserved`。用：

```text
<Subject 1> is partially preserved; her identity, facial features, hairstyle, outfit design, and pose remain, while her skin, hair texture, clothing materials, the background, and the lighting are completely restructured.
```

仅做 L1 精修且背景构图保留时，删去 `the background` 和 `clothing materials`，只留真正重做的属性。

道具：形状和位置都不变用 `is fully preserved.`，后面不准再描写；材质或发光被重写则用 `is partially preserved; its shape and position remain, while its material and glow are completely restructured.`

四种关系的完整判定见 `references/h3-core.md`。

## 三、思考方式：先诊断，再决策，最后写词

**这一步决定对不对味。** 完整七步推理链见 `references/reasoning-chain.md`，它是从 17 轮成功对话的 thinking 里提炼出来的，轮轮成立的稳定顺序。写任何提示词前先过一遍：

1. 拆需求：分"明说"和"隐含"。用户说"神了/对味"时，上一版风格包全部锁定，只换主题和场景。
2. 读图三栏：优点（必留的灵魂）/ 痛点（必清的缺陷，具体到物理层面）/ 潜力（可升格的符号道具）。每个痛点都要在成品段有一个正向改写句。
3. 定主题：先摆 2–3 个方向，按角色世界观母题选一个，起"四字意象·身份或动作"主题名。
4. 五层重构：机位 → 场景 → 光 → 材质 → 质感，每层只做一个主决策。
5. 套三段式：先定保留关系，再写变更属性。
6. 正向化自检：否定词、审核风险、跨档混词、痛点闭环、锚点保真。
7. 按固定结构交付。

迭代分支："再设计这个"继承风格包只换主题；"但 X 要改"只重跑 X 相关那一层，不推翻成功版本。

## 四、工作流

1. **读图三清单**：锚点（角色/IP、脸、发、瞳、服装结构、道具、姿势、表情）；缺陷（漫展、路人、栏杆、顶光、廉价化纤、假发、油光；只进 `ignore`）；故事钩子（从原图挑 2–4 个道具升格成故事装置）。
2. **定媒介档位**：按用户信号词从 M1 纯 2D 平涂 / M2 2.5D 厚涂 CG / M3 干净板绘 / M4 3D 游戏渲染 / M5 实拍精修 / M6 电影胶片做旧中选一档；只说“要质感”没方向时默认 M6；“写实与 CG 融合”用 M5 打底 + M2/M3 后期。用户提“神级公式/那套规则/对味的那套”直接调预设公式 A/B。一个画面不跨档拼词。
3. **选改造档位**：L1 精修保真（保留构图、背景、服装，只改皮肤、五官渲染、发丝、局部光）；L2 同场景升维（保留场景类型与构图，整理背景、重打光、升级材质）；L3 世界重写（只留身份、姿势、服装设计、核心道具，其余全换）。默认 L3，用户说“尽量基于原图”时降到 L1/L2。
4. **定类型片、起主题名**：从角色、IP、道具推导 1 个类型片，不要默认赛博霓虹，不要堆风格词。类型片：港风暗黑志怪、哥特恐怖、冷峻硬核动作、史诗历史、东方奇幻、中式民俗恐怖、旧胶片奇幻、日系复古未来。主题名用“四字意象·身份或动作”，如“暗黑圣堂·提灯者的晚祷”。
5. **五层设计**：机位与镜头语言（用户要透视感、低机位、画师视角时先定，见 `references/coser-director.md`）；场景（1 个地点 + 3–5 个道具 + 1 个动态元素）；光（1 个有动机的主光 + 1 个轮廓或环境光）；材质（逐件把廉价原物升维，写物理行为）；脸与发（保留骨相，只做局部精修）；胶片与镜头（按档位取词，做旧质量词见 `references/material-light-film.md` 第七节）。
6. **写提示词并自检**：按五块结构写成一段英文；默认无换行，若允许分段加 `--allow-newlines`。写完对照 `medium-spectrum.md` 纠偏表，确认没踩用户否决过的过头质感。

```bash
node scripts/check_coser_caption.mjs caption.txt
node scripts/check_coser_caption.mjs caption.txt --allow-newlines
node scripts/check_coser_caption.mjs caption.txt --json --ratio 3:4
```

## 五、输出格式

1. 中文标题加一句关键判断（主题名 + 最容易崩的 1–2 处）。
2. 设计三行：场景 / 光影 / 材质。
3. 素材分工表：编号 / 提供什么 / 必须排除什么。
4. 提示词代码块：一段英文，五块结构；无小标题、无项目符号、无推理过程。
5. 崩点表：3 条左右，只写本条特有的。
6. 目标画幅：按 `references/aspect-ratio.md` 取值。

JSON 模式仅在 ComfyUI 节点要求两字段时使用，见 `templates/json-mode.md`。

## 六、Cos 专属坑

| 坑 | 处理 |
|---|---|
| 漫展、路人、栏杆残留 | 槽位声明逐项 `ignore`，正文写全新场景，结尾写 `Exactly one person in the frame` |
| 廉价化纤、塑料盔甲 | 逐件写升维材质与物理行为，删除空泛的“高级感” |
| 假发毛躁、发片感 | `glossy painted clumps of strands` / `silky flowing strands` / `sleek and glossy` |
| 脸被重画成另一个人 | 人物判部分保留，保留身份与骨相；只改皮肤、眼妆、光线和局部轮廓 |
| 服装设计被自由发挥 | 关系句写明 `outfit design ... remain`；Part 3 只写材质与受力 |
| 多手、多腿、多人 | `Exactly one person in the frame, exactly two arms, two hands, ten fingers` |
| 道具像玩具、没有光 | 道具单独成 Subject，材质与发光重写；光源写成 `sole light source` |
| 2D 画风渗透回来 | STYLE LOCK 全局钉住目标质感；槽位排除平面画风；细节复述质感 |
| 厚涂笔触脏、油腻 | 转干净板绘：`clean digital brushwork` + `crisp color blocking`；但保留 `expressive yet neat painterly strokes`，别滑成光滑 CG |
| 2D 转实拍恐怖谷 | 槽位排除 `flat 2D anime rendering`、夸张五官比例；只借构图配色 |
| 多图联名画风被带跑 | 媒介只由主角图定义，联动图 `ignore its original art style`，只取设计和配色 |
| 修脸过度削骨、恐怖谷大眼 | 保留 `natural cute roundness` 和原笑容，只做轻微收束 |
| BJD 硅胶过头太假 | 删 `silicone`/`resin`/`doll`，换 `painterly`、`real human micro-textures` |
| 用户要性感或身材 | 只写剪裁、布料张力、自然轮廓、光影与材质，不写露骨词 |
| 用户说不要霓虹或不要太梦幻 | 删掉对应词，换成单一主光、低饱和、自然皮肤和胶片颗粒 |

完整清单见 `references/coser-quirks.md`，质感纠偏见 `references/medium-spectrum.md`。

## 七、自检

脚本检查：STYLE LOCK、槽位声明、`The target image` 概述、每个 Subject 恰好一句关系、完全保留标准短句、是否重写完全保留元素、否定主指令、是否写 `Exactly one person`、换行和文字引号。

脚本判不了的六项人工确认：媒介档位是否与用户信号词一致、有没有跨档混词（例如写实质感里混进 `painterly`）；主题是否来自这张原图；Part 3 是否只写变更属性；每个形容词是否有物理载体；原图背景和缺陷是否只在 `ignore` 里；用户否过的过头质感（脏笔触、硅胶娃娃、霓虹、太梦幻）是否真的删掉。

## 八、文件地图

```text
h3-image-coser/
├── SKILL.md
├── references/
│   ├── h3-core.md
│   ├── reasoning-chain.md        ← 对味七步推理链（怎么想，核心）
│   ├── medium-spectrum.md        ← 六档媒介光谱与质感纠偏表（写什么）
│   ├── coser-director.md
│   ├── style-lock-presets.md     ← 含用户认证的两套神级公式
│   ├── material-light-film.md
│   ├── coser-quirks.md
│   └── aspect-ratio.md
├── templates/
│   ├── coser-prompt-skeleton.md
│   └── json-mode.md
└── scripts/
    └── check_coser_caption.mjs
```

## 九、与其它技能的关系

`h3-image-edit-prompt-rewriter` 负责通用 H3 静帧编辑；本技能负责 Coser 照片到电影剧照的主题重构；`H3-scene-prompt-director` 负责视频时间轴、动态节拍与镜头设计。
