# 工作区记忆（AGENTS.md）

本文件由 AI 助手按需维护，记录用户对该工作区助手的长期要求；每个工作区一份。

## 通用要求

- 用中文回复、用中文写注释。
- 先读后改：动手前先读相关代码段（尤其文件末尾、以及被引用的定义）；文件被用户改动过（工具提示 stale/changed）就先重读再改，不要凭记忆改。
- 一次只做用户明确要求的事，不顺手重构无关代码。
- 每次改完必须做静态校验并如实汇报：语法 `python -c "import ast,io;ast.parse(io.open('SubstitutionReaction3.py',encoding='utf-8').read())"` + 行尾字节检查。
- 渲染职责按内容划分：
  - **API（`OrganicReactionTools/`）有修改时，必须由我用真实渲染的测试代码验证 API 功能是否符合预期**，不能只做静态检查、也不能只跑断言。做法：改 `test.py` 里对应的测试场景（含断言 + 可视化），跑 `manim -qh --disable_caching test.py <场景>`，并抽帧核对关键帧，确认"效果确实出现在画面里且位置正确"。抽帧用 PyAV（`av`，详见「工具与环境」）。
  - **动画代码（`SubstitutionReaction*.py` 等用户作品）的渲染由用户自己执行**，我不代替用户出片。判定标准：**项目根目录下的 `*.py`，只要不是 `test.py`，一律认定为非测试代码（用户作品）**，我不渲染、也不出片。
  - 渲染失败时先定位原因（环境 vs 代码）再决定怎么办，并如实说明未验证项及原因，不因报错就跳过验证。
- 封面等静态配图：纯黑底、白色 LaTeX（ctex）文本与白色线框为主体；允许非居中排版（标题左对齐 + 图示居右下）与少量彩色点缀（整套封面只用一两个彩色色相，不限定用在哪些对象上）；**视频画面本身仍保持纯白、居中**。
- 探讨化学原理（机理、副反应、选择性、反应性判断等）时，每个论断都必须有文献或教材支撑；区分「直接文献 / 教材共识 / 合理推断」，推断必须明确标注，不得当作定论。
- 画化学结构式保持正常键角：sp2 碳的键角一律 120°；sp3 碳只连不超过三个原子团时也尽量 120°；连四个原子团时参照现有画法（如 120°/60°/60°/120°）；不要出现 180° 键角的 sp2 碳。三元环 60°、SN2 背面进攻共线这类反应几何，允许在电子迁移开始前单独做一次临时旋转到位。

## 代码与文件约定

- 所有 Python 文件保持纯 CRLF（仓库 `.gitattributes` 已声明 `*.py text eol=crlf`）；改完用字节级检查确认「CRLF 数 == 总行数、裸 LF == 0」。
- 不要在工作区留下不必要的文件：临时探针脚本用完即删；审查结论写在对话里，不落盘生成报告；确需新建文件先问用户。
- 命名与文件既有风格一致：原子名用「元素 + 序号」（`C1`/`O1`/`X1`…）；变量用 `<原子>_<角色>`（`OH_mob`、`X4_negative`、`C2_X3_bond`）；步骤名用数字后缀（`step_oh_attack2`、`step_x_attack3`）。不要字母后缀、不要 camelCase。
- 讲解文字统一用 `Description(text=...)`；化学式写 `\mathrm{...}`，不要在 `\text{}` 里直接写 Unicode 希腊字母或 `^`。
- 字幕（`Description`）中提到的物质统一用结构简式等化学式表达，不要用中文文字；例如写 `\mathrm{-COR}`、`\mathrm{-SO_2R}`、`\mathrm{-PO(OR)_2}`，不写“酮羰基”“磺酰基”“二烷氧基磷酰基”。
- 多处讲解文字默认都落在同一坐标 `[0,-3,0]`，必须顺次替换、任一时刻只留一条，不能同时出现（会重叠）。
- **不要把“消失”的动画和“显示”的动画放在同一个 `self.play` 里**：例如一边 `FadeOut` 旧对象、一边 `FadeIn`/`Write`/`ShowText` 显示新对象时，旧对象还没淡完，新对象就已经出现，容易造成对象重叠。应拆成先后两个 `self.play`：先让旧对象消失，再显示新对象。
- **说明性文本（`Description`）的文本动画一律由用户自己添加，我不要写**：不写 `Write`/`FadeIn`/`FadeOut`/`ReplacementTransform` 等文本动画，也不替用户 `self.add`/`self.remove` 这些文本对象；我只把 `Description` 声明好。
- 用户说“参照前几部作品的代码”时，指的是**文本对象的声明位置**：每节开头用 `#descriptions` 块集中声明该节全部 `Description`（如 `SubstitutionReaction2.py`），画面代码里不出现文本的动画与增删。
- `StructuralFormula` 的 submobject 顺序决定 `Transform` 的逐项配对：做结构展开/缩写前，先重整子对象顺序使两侧对应。
- `text_offset`（`AtomicCluster` / `add_atom` / `register_atom`）是**固定位移**：它只随锚点平移，不随键或分子旋转（与 `RotateAtoms` 中电荷偏移的处理一致）。要让标签跟着分子转，须在动画结束后自行重设偏移。
- `text_offset` 给标签定位时，键的正对点应是**与键相连的那个字符的中心**（不是整段文字中心）；哪个字符由分子结构决定（`SO2Ph` 对 `S`、左侧的 `HO⁻` 对右边的 `O`），拿不准先问用户。位移按「该字符中心落在锚点上」算（同字号单独排该字符量宽度；字符在最左时即 `RIGHT*(整段宽/2-字符宽/2)`）。`Ph`、`Br`、`Tos` 这类较宽的原子（团）符号也要位移（沿键方向外移），免得键压到文字。
- 竖排标签（如吡咯的 `N\\[-2pt]H`、`H\\[-2pt]N`）同理，但位移是**竖直**的：键从下方连入时要让标签上移，使下方那个字符的中心落在锚点上（字号 35 时实测 `H\\[-2pt]N` 需上移 0.171，见 `test.py` 的 `TestPyrroleNHUp`）。量法与水平标签相同，但 `MathTex` 本体 `points` 为空，要先遍历 `get_family()` 收集字形点，再取该字形所在半区的中心。
- **协同的电子转移必须是一个动画**：若多步电子转移在化学上同时发生（如亲核试剂加成的同时环上双键位移、硝基 N=O 变化），要把各对变换放进**同一个** `ElectronMigrationStep` 的 `replace` 里，只用一个 `self.play(ElectronMigration(...))`，不要拆成多个 `play`，中间也不要加 `wait`。
- **所有测试代码必须写在仓库根目录的 `test.py`**（不被 git 跟踪），按场景类分块；不新建单独的测试文件，也不把测试混进根目录的其它 `*.py` —— 根目录下除 `test.py` 外的 `*.py` 一律是非测试代码。
- 根目录 `VideoCover.py` 专门生成 B 站封面：**一个封面一个独立场景类，场景名即封面名（不要都叫 `test`）**；模块内直接把分辨率固定为 1920×1080；封面图用 `manim VideoCover.py <场景名> -s` 保存末帧，产物在 `media/images/VideoCover/<场景名>_*.png`。

### 代码风格（实测约定）

以下风格由现有代码实测得出，新代码一律照此写。

**作品文件**（根目录除 `test.py` 外的 `*.py`）：

- 缩进 4 空格、禁用 Tab；续行用圆括号分组并把内容对齐到括号后一列；算术续行把运算符写在行首；不使用反斜杠续行。
- `=` 两侧不加空格（赋值与关键字参数一律 `name=value`）；逗号后不加空格（`self.play(FadeIn(a),FadeIn(b))`）。
- 运算符紧贴书写：`a+b`、`i*length_global`、`x==y`，不写 `a + b`（历史遗留仅 3 处带空格，新代码不要跟）。
- 字符串一律双引号，不用单引号、不用 f-string。
- import 只写一行 `from OrganicReactionTools import *`（manim 命名空间由包透出），不额外 import。
- 注释 `#` 紧接中文不带空格（`#水分子和氢氧根离子消失`）；节与节之间用横幅注释 `#-----------------------Haloform reaction-----------------------`。
- 空行：同一逻辑块内不空行，块与块之间 1 行，节与节之间最多 2 行。
- 行长不强制换行（实测 p95=102、最长 226）；过长表达式用括号分组，不要为压行宽写难读的代码。
- 命名：原子名「元素 + 序号」；变量 `<原子>_<角色>`；步骤 `step_<动作>` + 数字后缀；讲解文本 `text<序号>` 从 1 连续编号；变量不用 camelCase（历史遗留的原子名 `HplusR` 不回改）。
- 重复的动画流程**显式展开**，不抽成函数（不要 `perform_halogenation` 那种封装）。
- 节奏默认值：主要步骤 `run_time=1.5` 后跟 `self.wait(1.5)`；短过渡 0.8 / 0.5；倒放用 0.3（5 倍速）。
- 结构式操作固定套路：`bond_lookup.between` 取键、`atomic_clusters[name][Mobject]` 取文本；替换动画一律 `ReplacementTransform`；**对原子表的非动画修改放到 `self.play` 之后**（原因见「备注」的闪现坑）。

**测试文件**（仅 `test.py`，风格与作品文件不同，不要互相混用）：

- 用常规写法：注释写 `# 文字`（带空格），逗号后带空格。
- 一个场景一个 `class`；断言与可视化并重（现有 251 处 `assert`、47 处 `np.allclose` 坐标校验）。
- 测试代码只写在 `test.py`，不新建其它测试文件。

**包**（`OrganicReactionTools/`）：

- 与作品文件同样的紧凑写法（`=` / 逗号不加空格、4 空格缩进、双引号）。
- 函数写中文 docstring（用途、几何规格、参数含义与校验）；参数带类型注解，常用 `*` 限定关键字参数；校验失败一律 `raise ValueError("中文提示")`。

## 工具与环境

- 包 `OrganicReactionTools` 的权威说明是 `API_REFERENCE.md`（含文首「务必先读」的两条约定）；写代码前先查该文档与包源码，不靠猜。
  - 约定一：电荷类型必须与「原子有无文本标签」匹配 —— 无文本标签的原子只能用 `*_COORDINATE` 版。
  - 约定二：`ElectronCloud` 的 6 种分子轨道必须传两个真实存在的文本标签。
- Windows + PowerShell（`pwsh -Command`）：不支持 heredoc，多行脚本用 `@'...'@ | python -` 管道；`Get-Content` 控制台可能显示乱码，核对中文请用 read 工具。
- manim **0.22.0** / Python **3.12.10**（解释器 `D:\python312\python.exe`；旧路径 `D:\pythion312` 已废弃）；PyAV `av 19.0.1`（自带完整 libav*）合成视频，**不需要外部 ffmpeg**；依赖另有 numpy 2.5.3、Pillow 12.3.0。
- manim 0.22 的 CLI 把输出开关合并成 `--format`：`--write_to_movie`/`-g`/`-i`/`--custom_folders`/`--flush_cache` 已移除（清缓存改用 `manim cache clear`），`-p` 改为“打开已渲染的产物”；`-pqh`、`-s`、`-a`、`-o`、`--media_dir`、`--disable_caching` 仍可用，文件头的 `manim xxx.py test -pqh` 不受影响，产物路径仍是 `media/videos/<模块名>/1080p60/<场景>.mp4`。
- 只想验证 `test.py` 的断言、不想出片时用 `manim --dry_run -ql test.py -a`（跑完全部场景但不写媒体；2026-10 实测 23 场景全过）。它只替代“跑断言”，不能替代 API 改动后的真实渲染抽帧核对。
- 抽帧核对用 PyAV：`av.open(...)` → `container.seek(int(t / stream.time_base))` → `frame.to_image()`（Pillow 已装），无外部依赖、也不受 PATH 影响。
- 备选：B 站客户端自带的 `%APPDATA%\bilibili\ffmpeg\ffmpeg.exe`（正版 FFmpeg 3.0.1，2016 年构建，带上海哔哩哔哩数字签名、未改动）可用 `-ss <t> -i <mp4> -frames:v 1` 抽帧；但该二进制随客户端升级/卸载会变动或消失，且版本过旧，故只作后备，优先用 PyAV。
- `media\Tex\*.log` 的 `PermissionError [Win32 32]`（文件被占用）多数是**两个 manim 进程共用同一 media 目录**抢同一个 `.log`：串行渲染，或给并发的那次加 `--media_dir` 指到别处；若是真正的 LaTeX/dvisvgm 权限问题，再用管理员权限 + 外部 `--media_dir` 绕过。

## 当前目标

- 合集「有机化学机理动画」不再限定取代反应主题，后续视频的主题由用户另行指定。
- 封面生成见 `VideoCover.py`（当前合集总封面场景名 `CollectionCover`）。
- `SubstitutionReaction3.py` **已完成**：整部「一些常见的取代反应机理」教学动画（加成-消除机理 → 羰基活泼 α-H 亲电取代 → 卤仿反应）全部做完，并经用户渲染确认，**无需继续开发**。

## 备注

- 两个反复踩到的「场景成员关系」坑：
  1. `electron_migration`（以及某些 `self.add(...)`）会把 `StructuralFormula` 从 `Scene.mobjects` 中**拆散**；此后往结构式里新增的对象必须显式 `self.add(...)` 才会渲染。注意 `FadeIn`/`Create`/`Write` 是 introducer，`Scene.add_mobjects_from_animations` 会跳过它们，只加 `FadeIn` 救不回来。
  2. `rotate_atoms` 的动画 `mobject` 就是结构式本身且不是 introducer，会把结构式**重新聚合回场景**；此后 `sf.add(x)` 会立刻渲染 x。所以「替换原子文本」这类改动要把原子表更新（`remove` / `atomic_clusters[...][Mobject]=` / `add`）放到 `self.play` **之后**，否则新标签会在形变前闪现。
- `rotate_atoms` 会带着挂在该原子上的电荷一起动（动画内部逐帧 `sf.charges[name].move_to(...)`）；因此不要旋转后再手动平移该电荷，否则会平移两次、电荷飞到画面外。电荷位置只在旋转动画里交给 `rotate_atoms` 处理。
- manim 0.22 的场景成员语义（实测）：`ReplacementTransform` 收尾走 `Scene.replace`，它在**父组里就地换掉子对象**、不解散分组；只有 `Scene.remove`（`FadeOut`、`self.remove` 的收尾）会经 `restructure_mobjects` 把组拆开——“拆散”只由后者引起。
- manim 的 `FadeOut` 收尾会走 `clean_up_from_scene` → `interpolate(0)`，把对象的**透明度复原成 1**（实测 0.0 → 1.0，它只是不在场景里而已）。所以已淡出的对象**必须从组里 `remove`**，否则之后整组再 `FadeOut` 时 manim 会把组重新加回场景，这些对象以不透明度 1 重新出场（闪现）。
- manim 0.22 把 `Mobject.get_width/get_height/get_depth/get_points` 降为兼容层（返回同名属性并抛 `DeprecationWarning`）；新代码一律用 `.width/.height/.depth/.points`（仓库现有代码没有调用它们）。
- 渲染产物：`media/videos/SubstitutionReaction3/1080p60/test.mp4`（用户渲染后会显示为已修改）。
