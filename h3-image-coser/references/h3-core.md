# H3 核心：三段式、四关系、五纪律

本文件把 `h3-image-edit-prompt-rewriter` 的通用规则压缩成 Coser 能直接复用的版本。完整版以原技能为准，这里只保留判断依据。

---

## 一、三段式

```text
Part 1  参考元素定义   The ... in <Picture N> is <Subject N>.
Part 2  目标与关系     The target image shows ... / 每个 Subject 一句关系
Part 3  变更与新增     只写变了的、新增的、物理整合后果
```

- Part 1 是索引：够识别即可，不要复述全貌；文字必须逐字全录。
- Part 2 是合同：每个 Subject 独立一句，不合并；概述句必须 `The target image` 开头。
- Part 3 是差值：可以写厚，但只在变更范围内。

**禁止**：把保留内容重写一遍；用 `Define <Subject 1>` / `Part 1:` / `Step 1` 等结构指令；用 `the reference images` / `all inputs` 这类模糊指代。

---

## 二、四种保留关系

| 关系 | 判定 | 句式 |
|---|---|---|
| 完全保留 | 身份、外观、数量、姿态、位置、拓扑、角色全都没变 | `<Subject N> is fully preserved.` 独立成句，不加补充 |
| 部分保留 | 还能认出来，但至少一个相关属性变了 | `<Subject N> is partially preserved; ... remain, while ... changes.` |
| 属性转移 | 一个源属性被复制到另一个载体 | `<Subject 1> supplies the exact ... transferred to <Subject 2>.` |
| 弱引用 | 只借笼统气质、风格、配色逻辑，不要求精确匹配 | `<Subject 1> serves as a weak ... reference ...` |

判定顺序：整体没变 → 完全保留；只是属性被搬走 → 属性转移（把属性单独定义）；还能认出但有属性变了 → 部分保留；只剩气质 → 弱引用。

**母不能全留，除非子也没动。** 一个人的衣服、材质、背景或打光变了，人就不能判完全保留。

---

## 三、Coser 常见关系句

### 人物 + 全场景重构（L3）

```text
<Subject 1> is partially preserved; her identity, facial features, hairstyle, outfit design, and pose remain, while her skin, hair texture, clothing materials, the background, and the lighting are completely restructured.
```

### 人物 + 同场景升维（L2）

```text
<Subject 1> is partially preserved; her identity, facial features, hairstyle, outfit design, and pose remain, while her skin, hair texture, clothing materials, and lighting are restyled.
```

### 人物 + 只修脸（L1）

```text
<Subject 1> is partially preserved; her identity, pose, outfit, and the background composition remain, while her facial contours, skin texture, eye makeup, and lighting on the face are refined.
```

### 道具

```text
<Subject 2> is fully preserved.
<Subject 2> is partially preserved; its shape and position remain, while its material and glow are completely restructured.
```

---

## 四、五条纪律

1. 完全保留后永不再描写它，只能把 `<Subject N>` 当空间锚点。
2. 部分保留的 Subject，Part 3 只写变了的属性，不复述留下的身份、姿势、服装设计。
3. 文字与数据逐字写全，一次在 Part 1 记源，一次在 Part 3 写结果。
4. 不许把源图完整重述一遍来凑厚度。
5. 不为了凑类型而制造 Subject。

## 五、Subject 粒度

只问一句：**这个部件需要自己的保留或变更判断吗？** 需要才拆。

- 人整体换背景：人一个 Subject，背景不建 Subject（被替换，正文写新背景）。
- 人物保留，手里灯笼要发光：人一个 Subject，灯笼一个 Subject。
- 服装更换来自另一张图：人一个 Subject，服装一个 Subject。
- 脸只修局部、服装姿势都没变：整个人一个 Subject，脸作为变化属性，不单拆。
