# Coser 专属坑与修法

按出现频率排序。每条都从 H3 的“正向物理事实”出发，不用否定句压。

---

## 1. 原背景、路人、栏杆残留

**现象**：脸和衣服升级了，但背景还留着一半漫展、路人、灯架、海报。

**原因**：槽位声明只写了一个笼统的 `ignore background`，正文也没有把新环境写厚。

**修法**：
- 槽位声明逐项排除：`ignore the daylight background, the crowd, the metal railing, the black stool, and the flat lighting`。
- 正文写新环境的地点和 3 个道具：`The background is a dark, abandoned ancient manor corridor ...`
- 结尾写 `Exactly one person in the frame.`

## 2. 衣服像廉价化纤、盔甲像塑料

**现象**：原图本身材质便宜，输出把廉价感一起保留。

**修法**：把材质判为“变更属性”，在 Part 3 逐件写材质与物理行为。不要写 `high quality fabric`，写 `heavy, luxurious royal velvet`、`weathered forged steel with battle scratches`、`pristine, pearlescent fabric`。

## 3. 假发毛躁、发片感、塑料丝反光

**修法**：写 `glossy painted clumps of strands`、`silky, cascading painted clumps`、`sleek and glossy`。不要写 `realistic hair strands everywhere`，那会把飞丝和毛躁一起召唤回来。

## 4. 脸被重画成另一个人

**现象**：面部变漂亮了，但不像原图的人；或者所有人都变成同一个瓜子脸。

**修法**：
- 人物判 `partially preserved`，保留 `identity, facial features`。
- 只改皮肤、眼妆、光影和轻微骨相：`slimmer jawline`、`delicate nose bridge`、`cleaner eyeliner`。
- 不写“换脸”“变成另一个人”“不同种族/年龄”。保留原有可爱圆脸时，写 `keeps her natural cute roundness`，只在颧骨和下颌做轻微收束。

## 5. 服装设计被模型自由发挥

**现象**：说保留原服装，结果花纹、配色、剪裁全变了。

**修法**：
- 槽位声明逐个列出服装特征：颜色、领口、袖子、刺绣、配饰。
- 关系句写 `outfit design ... remain`。
- Part 3 只写材质的升级（从化纤到真丝、从塑料到金属），不写新款式。

## 6. 多手、多腿、多人

**修法**：在成品段末尾写 `Exactly one person in the frame, exactly two arms, two hands, ten fingers.` 如果手伸向镜头，可加 `slightly out of focus to create a strong POV depth`，既保留张力又避开手指崩坏。

## 7. 道具像玩具、不发光

**修法**：让道具独立成 Subject。材质与发光重写：`The lantern in her hand emits a warm, intense golden glow, acting as the sole light source.` 如果道具完全不变，就判完全保留，不要在 Part 3 再描述它。

## 8. 2D 画风渗透回来

**现象**：给写实参考加 2.5D CG 或电影感，输出一半二次元平涂。

**修法**：三件套：
1. 槽位声明剔除原渲染：`ignore its flat 2D anime rendering`。
2. STYLE LOCK 放最前，钉住目标媒介。
3. 细节处复述：`glossy painted clumps of strands`、`natural skin texture with a soft matte finish`、`high-end CG retouching`。

## 9. 用户要性感或身材升级

**做法**：只写剪裁、布料张力、自然轮廓、光影和材质。例如 `the dress follows her natural silhouette`、`the fabric pulls taut across the waist`、`soft highlights trace the collarbone`。不写露骨词，不写身体器官，不涉及疑似未成年人。

## 10. 用户说“不要霓虹”“太土”“不要太梦幻”

**修法**：不要在原提示词上叠 `less neon`。直接换光型和 STYLE LOCK：
- 不要霓虹：单一冷白主光、深阴影、低饱和、哑光战术皮、雨夜。
- 不要太梦幻：去掉 high-key 和星尘，换暮色旧温室、侧光、褪色、萤火虫、胶片颗粒。
- 太像影楼：去掉对称正面光，换侧逆光、明暗对照、手持抓拍感、轻微动态模糊。

## 11. 中式恐怖的反差做不出来

**原因**：人物和背景都写成同一种阴森颜色，反差消失。

**修法**：两套光色分开写。人物一侧写 `exquisite, pristine pearlescent fabric`、`cold-blue spotlight from above`；背景一侧写 `dim, eerie yellow ambient light`、`hanging white paper lanterns`、`drifting ash of burning joss paper`。再加一句 `a striking contrast between ... and ...` 只是点题，真正的对比靠两套光与材质。

## 12. “尽量基于原图”被当成 L3 重写

**修法**：先降档到 L1 或 L2。关系句保留更多类别，Part 3 只写最小变更集：只修脸就只写脸、皮、发、局部光；只升维就只写背景整理、光、材质，不换场景。

## 13. 服装或道具上有文字、Logo

**修法**：可读文字用单引号逐字写出；不想保留的字，写 `the fabric surface is plain and unlettered` 并在槽位声明点名 `ignore the printed text on the chest`。不要发明原图没有的文字。

## 14. 厚涂笔触脏、油腻（用户轮 64/69/72）

**现象**：要厚涂，出来的笔触脏、妆腻、有刮刀杂色；或者为了去油腻加太多 clean，滑成光滑 3D CG，丢了手绘呼吸感。

**修法**：
- 脏来自 `impasto`、`oil painting`、`visible painterly brushstrokes`。嫌脏就转“干净板绘”：`clean digital brushwork`、`crisp color blocking`、`smooth color transitions`、`zero muddy textures`。
- 但不要为了干净把笔触全删光，否则变 M4 光滑 CG。保留 `expressive yet neat painterly strokes` 这类“干净但有笔触”的词。
- 完整替换表见 `medium-spectrum.md` 第三节 M3。

## 15. 2D 转实拍的恐怖谷（用户轮 104/105/106）

**现象**：把二次元截图转写实，模型把大眼睛、平涂色块、夸张表情带进写实画面，产生恐怖谷。

**修法**：
- 槽位声明必须排除：`ignore its flat 2D anime rendering, cel-shaded colors, thick outlines, and exaggerated anime facial proportions`。
- STYLE LOCK 钉死写实媒介，用 `photorealistic`，结尾写 `natural human facial proportions`。
- 只借构图、配色、姿势，不借五官比例。

## 16. 多图联名时画风被参考图带跑（用户轮 116/117）

**现象**：做游戏联名皮肤，主角是 3D 游戏渲染，结果被联动角色的 2D 原画带成平涂。

**修法**：
- 槽位声明分工写死：主角图 `use ... and the overall 3D game render style only`，联动图 `use its design and color scheme only`。
- 联动图明确 `ignore the other character's original art style`。
- 媒介只由主角图定义，联动图只提供外观设计和配色。

## 17. 修脸过度：削骨、恐怖谷大眼（用户轮 120）

**现象**：为了美颜把圆脸削成锥子脸，眼睛放大成恐怖谷，丢了原图神态和笑容。

**修法**：
- 用户明确“底图锚定”时，关系句保留 `natural cute roundness` 和 `exact joyful expression`。
- 只做轻微收束：`slimmer jawline`、`delicate nose bridge`，不写 `dramatically reshaped face`、`enlarged eyes`。
- 保留原有笑容、神态、构图，不去改身份和骨相。

## 18. BJD 硅胶过头、太假（用户轮 24/26）

**现象**：要 2.5D 高P 感，结果变成完全的硅胶娃娃，丢掉人味。

**修法**：删掉 `silicone`、`resin`、`doll`，换成 `painterly thick-painting retouching`、`semi-realistic 2.5D illustration`、`real human micro-textures`；皮肤保留 `microscopic skin grain` 和 `soft matte finish`。见 `medium-spectrum.md` 纠偏表。

---

## 输出前最后检查

- 原图背景和路人是否只出现在 `ignore`？
- 人物关系句是否没有写成 `fully preserved`？
- 服装设计是否被判为保留，只改了材质？
- 道具独立判定了吗？是否与 Part 3 一致？
- 是否写了 `Exactly one person in the frame` 或 `exactly two hands`？
- 有没有 `no / without` 被当作主要指令？
- 有没有露骨词或疑似未成年人的性感化描写？
- 媒介档位（M1–M6）是否和用户信号词一致？有没有跨档混词（例如写实质感里混进 `painterly` 或平涂词）？
- 用户否过的过头质感（脏笔触、硅胶娃娃、霓虹、太梦幻）是否真的删掉了，而不是只加了反向词？
