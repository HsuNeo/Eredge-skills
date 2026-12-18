# 3X-UI 视觉基准与易造价采用决定

本文件供 `eredge-web-style/SKILL.md` 按任务引用。它记录可核查的视觉事实，不是待复制的上游页面实现，也不代表已经完成任何产品改造或服务器发布。

## 1. 固定版本与证据口径

- 参考项目：[MHSanaei/3x-ui v3.10.2](https://github.com/MHSanaei/3x-ui/tree/v3.10.2)。固定 commit：`608ef4e4010bf83e2e78328e08f77efc051ad4d7`；不随上游 `main` 自动漂移。
- 依赖基准：`antd 6.6.5`、`@ant-design/icons 6.3.4`、`@ant-design/icons-svg 4.6.0`；来源见 [package-lock.json](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/package-lock.json#L123)。颜色计算涉及的依赖为 `@ant-design/colors 8.0.1`、`@ant-design/fast-color 3.0.1`、`@ant-design/cssinjs 2.1.2`、`@ant-design/cssinjs-utils 2.1.2`。
- 下文“显式”表示上游 CSS 或主题配置直接声明；“依赖默认”表示上游未覆盖，沿用上述版本 Ant Design；“算法值”表示用固定版本 `theme.getDesignToken` 加上上游主题覆盖实际解析的结果，不是截图取色。组件值另用该版本 `prepareComponentToken` 核对。
- 这里的算法值用于建立参考，不要求现有项目更换技术栈。
- RGBA 和 `color-mix` 保留原语义；不得把合成到某一背景后的截图颜色反推成所有页面通用的固定色。

## 2. 字体、字号与行高

### 2.1 全局字体事实

上游没有加载专用中文 Web 字体，也没有在主题中声明“微软雅黑”“思源黑体”等特定简体中文字体。标准 Ant Design 组件沿用以下 `fontFamily`；不要擅自把另一款中文字体加到前面后仍称为“原站同款”。

```css
-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
'Helvetica Neue', Arial, 'Noto Sans', sans-serif,
'Apple Color Emoji', 'Segoe UI Emoji', 'Segoe UI Symbol', 'Noto Color Emoji'
```

代码字体 `fontFamilyCode` 为 `'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, Courier, monospace`。部分上游日志、配置、版本文字另用 `ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace`；不能把等宽字体套到普通中文正文。

证据链：`frontend/index.html` / `login.html` → `src/main.tsx:4-7` / `src/entries/login.tsx:3` 加载 `antd/dist/reset.css` → 组件通用样式使用主题 `fontFamily`。`reset.css:16-22` 对 HTML 仅声明 `sans-serif`。`src/hooks/useTheme.tsx:115-137` 没覆盖字体；生产服务 `internal/web/controller/dist.go:96-153` 也不注入字体。简中语言切换只选择翻译，不绑定字体。

**一致性要求**：复制同一字体栈只是起点。首次改造须在同一 Windows、浏览器版本、缩放和显示比例下，检查原站与目标页的实际 Rendered Fonts，覆盖“序号、项目名称、计量规则、易造价、大眼夹、登录、下载”等中文及数字。记录实际使用字体后再判定字形一致；未核实不得声称简中字体完全一致。系统、字体安装和浏览器不同会触发不同回退。若以后需要跨设备锁定同一字体，应另行确定字体文件来源和分发许可，本 Skill 不自行附带或分发系统字体。

### 2.2 固定尺度

| 用途 / token | 字号 | 行高 | 来源与限制 |
| --- | ---: | ---: | --- |
| 正文 `fontSize` / `lineHeight` | 14px | 22px，即 `22/14` | AntD 依赖默认；普通控件、表格沿用 |
| 小字 `fontSizeSM` / `lineHeightSM` | 12px | 20px，即 `20/12` | AntD 派生值；不把所有说明缩到此尺寸 |
| 大字 `fontSizeLG` / `lineHeightLG` | 16px | 24px | AntD 派生值 |
| `fontSizeXL` | 20px | 由具体组件确定 | 不能仅凭字号猜行高 |
| 标题 H1 / H2 / H3 / H4 / H5 | 38 / 30 / 24 / 20 / 16px | 46 / 38 / 32 / 28 / 24px | AntD 标题 token；不要求业务页逐级全部使用 |
| 强调 `fontWeightStrong` | — | — | 600，AntD 默认；表头使用这一字重 |
| 侧栏品牌 | 18px、600 | `.brand-block` 为 1.1 | 上游显式，字距 0.5px |
| 概览统计值 / 标题 | 17 / 11px | Statistic 组件自身样式 | `useTheme.tsx:83-86` 显式；不是整个网站正文尺度 |
| 侧栏版本 | 13px、500 | 未单独锁定 | `AppSidebar.css:281-293`；使用等宽栈 |
| 登录品牌 / 欢迎标题 | 28 / 32px，700 | 欢迎标题 1.2 | `LoginPage.css:331-368` 显式；属于登录专页 |

字号来源：[AntD seed](https://unpkg.com/antd@6.6.5/lib/theme/themes/seed.js)、[genFontSizes](https://unpkg.com/antd@6.6.5/lib/theme/themes/shared/genFontSizes.js)、[genFontMapToken](https://unpkg.com/antd@6.6.5/lib/theme/themes/shared/genFontMapToken.js)、[alias](https://unpkg.com/antd@6.6.5/lib/theme/util/alias.js)。字号生成器用 `(fontSize + 8) / fontSize` 生成对应行高；具体组件若覆盖，仍以组件为准。

## 3. 浅色与普通深色配色

来源：[上游主题配置](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/hooks/useTheme.tsx#L37)、[页面壳](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/styles/page-shell.css#L1)、AntD [浅色算法](https://unpkg.com/antd@6.6.5/lib/theme/themes/default/colors.js)、[深色算法](https://unpkg.com/antd@6.6.5/lib/theme/themes/dark/colors.js)、[语义别名](https://unpkg.com/antd@6.6.5/lib/theme/util/alias.js)。下面深色均指普通深色，排除上游 ultra-dark。

| 用途 / token | 浅色 | 普通深色 | 性质 |
| --- | --- | --- | --- |
| 工作页背景 `--bg-page` | `#e6e8ec` | `#1a1b1f` | 上游页面 CSS 显式 |
| 页面卡片 `--bg-card` / `colorBgContainer` | `#ffffff` | `#23252b` | CSS 显式；深色 token 同步显式 |
| 全局 `colorBgBase` | `#fff` | `#1a1b1f` | 浅默认，深显式 |
| 全局 `colorBgLayout` | `#f5f5f5` | `#1a1b1f` | 浅依赖默认，但工作页使用上面的 `--bg-page`，不可混淆 |
| 侧栏背景 | `Layout.lightSiderBg=#ffffff` | `Layout.siderBg=#15161a` | 浅依赖默认，深显式；移动抽屉深色也显式 `#15161a` |
| 深侧栏子菜单 / 弹出子菜单 | 浅色按 Menu 默认 | `Menu.darkSubMenuItemBg=#1a1b1f` / `darkPopupBg=#23252b` | 深色显式 |
| 浮层 `colorBgElevated` | `#ffffff` | `#2d2f37` | 浅默认，深显式；Dropdown/Modal 等按各自 token 映射 |
| 正文 `colorText` / 标题 `colorTextHeading` | `rgba(0,0,0,0.88)` | `rgba(255,255,255,0.85)` | 依赖默认 / 算法值 |
| 次文字 `colorTextSecondary` / 标签 `colorTextLabel` | `rgba(0,0,0,0.65)` | `rgba(255,255,255,0.65)` | 依赖默认 / 算法值 |
| 弱字 `colorTextTertiary` / 描述 `colorTextDescription` | `rgba(0,0,0,0.58)` | `rgba(255,255,255,0.45)` | 浅显式加强对比；深算法值 |
| 更弱文字 `colorTextQuaternary` | `rgba(0,0,0,0.25)` | `rgba(255,255,255,0.25)` | 算法值；不可代替正文 |
| 占位 `colorTextPlaceholder` | `#767676` | `rgba(255,255,255,0.25)` | 浅显式，深依赖别名 |
| 禁用文字 `colorTextDisabled` | `rgba(0,0,0,0.25)` | `rgba(255,255,255,0.25)` | 依赖别名；同时提供禁用行为 |
| 通用边框 `colorBorder` | `#d9d9d9` | `#50566e` | 固定依赖与基底下的算法值 |
| 次边框 `colorBorderSecondary` | `#f0f0f0` | `#414659` | 全局算法值；不要误替换成 Card 专用值 |
| 卡片自身 `Card.colorBorderSecondary` | 沿用全局 | `rgba(255,255,255,0.06)` | 深色仅 Card 组件显式覆盖 |
| 分隔 `colorSplit` | `rgba(5,5,5,0.06)` | `rgba(171,187,252,0.22)` | 固定版本别名算法合成；不是截图取色 |
| 填充 `colorFill` | `rgba(0,0,0,0.15)` | `rgba(255,255,255,0.18)` | 算法值 |
| 次填充 `colorFillSecondary` | `rgba(0,0,0,0.06)` | `rgba(255,255,255,0.12)` | 算法值；`colorBgTextHover` 取此值 |
| 三级填充 `colorFillTertiary` | `rgba(0,0,0,0.04)` | `rgba(255,255,255,0.08)` | 算法值；禁用容器 `colorBgContainerDisabled` 取此值 |
| 四级填充 `colorFillQuaternary` | `rgba(0,0,0,0.02)` | `rgba(255,255,255,0.04)` | 算法值 |
| 全局主色 `colorPrimary` | `#1677ff` | `#1668dc` | 浅 seed，深算法值 |
| 全局主色 hover / active | `#4096ff` / `#0958d9` | `#3c89e8` / `#1554ad` | 算法值 |
| 主色淡底 `colorPrimaryBg` / `colorPrimaryBgHover` | `#e6f4ff` / `#bae0ff` | `#15325b` / `#15417e` | 算法值；用于相应控件，不代替导航 CSS 的透明混色 |
| Button 主色 / hover / active | `#0958d9` / `#2468e5` / `#073ea8` | 沿用深色全局主色组 | 浅色 Button 组件单独显式覆盖，全局主色没有因此改成 `#0958d9` |
| 错误文字 `colorErrorText` | `#cf1322` | `#dc4446` | 浅显式，深算法值 |
| 成功文字 `colorSuccessText` | `#237804` | `#49aa19` | 浅显式，深算法值 |

深色边线的色相来自固定算法对 `#1a1b1f` 基底的处理，不能用“后台通常是灰色”改写事实。实际落地若发现可读性问题，修订项目 token 并注明为本项目决定，不能声称是原站原值。

### 3.1 导航、表格、浮动菜单的状态色

| 对象 / 状态 | 浅色 | 普通深色 | 来源 |
| --- | --- | --- | --- |
| 侧栏普通文字与图标 | `Menu.itemColor=rgba(0,0,0,0.88)` | `Menu.darkItemColor=rgba(255,255,255,0.65)` | AntD Menu 默认；图标继承文字色 |
| 侧栏选中项 | 主色文字；主色 20% 与透明混合背景 | 同一规则，使用深色全局主色 | `AppSidebar.css:356-360` 显式；不是 hover 20% |
| 侧栏未选中项 hover / active | 主色文字；主色 10% 与透明混合背景 | 同一规则 | `AppSidebar.css:363-370` 显式；不覆盖禁用项 |
| 通用 Dropdown 菜单 hover | 主色文字；主色 14% 与透明混合背景 | 同一规则 | `page-shell.css:102-119`；排除危险项、禁用项 |
| Dropdown 分隔线 | `colorBorder` | `rgba(255,255,255,0.12)` | `page-shell.css:122-127` 显式 |
| 表头背景 `Table.headerBg` | `#fafafa` | `#2c2e33` | AntD Table 默认：四级填充合成到容器背景 |
| 表头文字 `Table.headerColor` | `rgba(0,0,0,0.88)` | `rgba(255,255,255,0.85)` | 取 `colorTextHeading`，字重 600 |
| 表格边线 `Table.borderColor` / 表头短分隔 `headerSplitColor` | `#f0f0f0` | `#414659` | 默认取全局 `colorBorderSecondary` |
| 表行 hover `Table.rowHoverBg` | `#fafafa` | `#2c2e33` | 同表头合成公式 |
| 表行选中 `rowSelectedBg` / 选中后 hover `rowSelectedHoverBg` | `#e6f4ff` / `#bae0ff` | `#15325b` / `#15417e` | 默认取 `controlItemBgActive` / `controlItemBgActiveHover` |

导航背景使用 `color-mix(in srgb, 主色 N%, transparent)`，保留透明度叠加；不能将 20% 的选中背景误写为 20% 的纯白混色。表格值来源：[Table prepareComponentToken](https://unpkg.com/antd@6.6.5/lib/table/style/index.js)，Menu 值来源：[Menu prepareComponentToken](https://unpkg.com/antd@6.6.5/lib/menu/style/index.js)。

## 4. 布局、控件与尺寸

| 元素 | 固定参考 | 来源 / 范围 |
| --- | --- | --- |
| 桌面侧栏 | 展开 220px，收起 72px；未固定时悬停展开，固定时常开 | `AppSidebar.tsx:56-58,193-199,369-397`；侧栏 sticky，顶部 0，高 100vh |
| 侧栏菜单 | 图标＋文字；收起只保留图标；40px 项高、4px 上下外边距、8px 项圆角为 Menu 默认 | `AppSidebar.css:19-22` 将图标定为 16px；移动抽屉另为 48px 行高、0 外边距、0 圆角，不能混用 |
| 侧栏顶部 | 品牌行高 58px；左右内边距依次 24px / 16px | `AppSidebar.css:33-43` |
| 移动导航 | 768px 以下使用抽屉；宽度 `min(82vw, 320px)` | `AppSidebar.tsx:458-468`、`AppSidebar.css:316-335` |
| 常规工作页 | 桌面内容外边距 24px；多种列表页小屏改为 8px | `page-shell.css:72-88`；总览小屏有独立规则，不扩大为全站统一 8px |
| 概览模块 | 模块间距 12px、内边距变量 20px；小屏 8px / 14px | `IndexPage.css:5-23` |
| 主体卡片 | 圆角 12px；浅色轻阴影 `0 1px 2px rgba(0,0,0,0.04)` | `page-cards.css:1-27`；深色为黑色 .4 阴影加白色 .03 内部顶线 |
| 一般控件 | `controlHeight=32px`，SM 24px，LG 40px；`borderRadius=6px`，SM 4px，LG 8px | AntD seed 与派生 token；主卡片 12px 是独立覆盖 |
| Switch | 普通轨道最小宽 44px、高 22px；白色滑块 18px；轨道内边距 2px | AntD Switch 默认；small 为最小宽 28px、高 16px、滑块 12px；有文字时允许变宽 |
| Switch 状态 | 关闭取 `colorTextQuaternary`，关闭 hover 取 `colorTextTertiary`；开启取主色，hover 取主色 hover；禁用整体透明度 0.65 | [Switch 样式](https://unpkg.com/antd@6.6.5/lib/switch/style/index.js)；不能只画出滑块而遗漏键盘、加载和禁用状态 |
| 紧凑表格 | `size="small"`；单元格上下/左右内边距各 8px，字号仍为 14px | `InboundList.tsx:365-376`、AntD Table 默认；行高由内容、行高与边线共同形成，不凭截图硬锁 |
| 行内操作 | 编辑图标＋三点更多，文字型小按钮，图标字号 16px，点击展开菜单 | `RowActions.tsx:109-135`；危险操作独立分组并用语义红色 |
| 长菜单 | 最大高度 `calc(100vh - 32px)`，内部纵向滚动 | `page-shell.css:95-100` |

本项目交互表格要求完整、清晰、对齐的竖向列分隔线；不能因为参考站主要展示短表头分隔线就省略业务表格列线。编号、编码、单位、序号与其他字段的对齐继续执行所属项目规则。

## 5. 图标体系

优先直接使用锁定版本 Ant Design 的同名 **Outlined** 图标；非 React 页面提取同一 MIT 图标定义为本地 SVG，不为图标引入整套 React。不得换成另一套“看起来差不多”的图标或用 Emoji 代替。

| 语义 | 原站图标名 |
| --- | --- |
| 概览 / 入站 / 客户 | `DashboardOutlined` / `ImportOutlined` / `TeamOutlined` |
| 分组 / 节点 / 主机 | `TagsOutlined` / `ClusterOutlined` / `GlobalOutlined` |
| 出站 / 路由 | `ExportOutlined` / `SwapOutlined` |
| 设置 / 工具 / API / 推广合作 | `SettingOutlined` / `ToolOutlined` / `ApiOutlined` / `CrownOutlined` |
| 编辑 / 更多 / 复制 / 删除 | `EditOutlined` / `MoreOutlined` / `CopyOutlined` / `DeleteOutlined` |
| 搜索 / 退出 / 文档 | `SearchOutlined` / `LogoutOutlined` / `ReadOutlined` |
| 固定 / 主题 | `PushpinOutlined`、`PushpinFilled`；`SunOutlined`、`MoonOutlined`、`MoonFilled` |

这些主要图标已核对 `@ant-design/icons-svg@4.6.0` 定义：`viewBox="64 64 896 896"`，用闭合填充路径构成线性轮廓；渲染器设宽高 `1em`、`fill="currentColor"`。它们不是统一的 `stroke-width:1px` 描边图标。直接复用时保留各文件原始路径、viewBox、比例与内部留白，不统一重画路径或硬改 viewBox。

确实没有适合语义的现成图标时，才绘制本地 SVG。以相邻原图标在 16px 下的视觉轮廓重量、边角处理、空白和重心为准；可用原坐标画布匹配，不强制所有自绘路径使用同一像素描边。至少与 3 个相邻同源图标并列检查浅深色和 100% 显示效果。固定、主题等状态允许使用原站的 Filled 变体，不把“主要采用 Outlined”误解为禁止同源实心状态。

来源：[AppSidebar 图标与映射](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/layouts/AppSidebar.tsx#L7)、[RowActions](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/pages/inbounds/list/RowActions.tsx#L3)、[SettingOutlined 定义](https://unpkg.com/@ant-design/icons-svg@4.6.0/es/asn/SettingOutlined.js)、[图标渲染器](https://unpkg.com/@ant-design/icons@6.3.4/es/components/IconBaseTwoTone.js)。

## 6. 推广位与登录页参考

### 6.1 推广卡片

原站的推广组件有 `banner`、`compact`、`card` 三种变体；默认是 banner，总览页使用它；登录页明确使用 compact。引用位置只证明原站这些页面的行为，不等于本项目自动在每个页面插入广告。

| 部分 | 横幅 banner | 紧凑 compact |
| --- | --- | --- |
| 容器 | 1px 次边框，`borderRadiusLG`（默认 8px），卡片背景；hover 边框主色 | 同一容器基础规则 |
| 内边距 / 间距 | 12px 16px / 12px | 8px 10px / 行列间距 4px 8px |
| 标志 | 40×40px，8px 圆角，`object-fit:contain`，浮层底色 | 28×28px，沿用同一比例规则 |
| 标题 / 说明 | 标题 600；说明 13px、次文字色 | 标题 13px、最多 2 行；说明 12px、最多 4 行 |
| 标记 | 11px，18px 行高，左右内边距 6px、4px 圆角、通用边框、弱文字色 | 同一标记，位置进入紧凑布局 |
| 访问入口 | 13px、主色，横幅右侧显示标记＋访问入口 | 主体整体可点击；完整标题和说明放入提示 |
| 关闭按钮 | 28×28px，6px 圆角，弱字色；hover 使用正文色和三级填充 | 22×22px，右上角距边 4px，图标 11px |

窄屏横幅在 576px 以下换行，主内边距变为 10px 12px。来源：[SponsorCard.css](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/components/sponsor/SponsorCard.css)、[SponsorCard.tsx](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/components/sponsor/SponsorCard.tsx)、[总览插槽](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/pages/index/IndexPage.tsx#L217)、[登录插槽](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/pages/login/LoginPage.tsx#L251)。

本项目内容使用易造价、大眼夹的真实品牌原件、下载和推广信息；不沿用上游第三方赞助商标志、链接、承诺或“赞助”身份。推广位置、关闭保存期限与页面适用范围以主 Skill 的已定规则为准，不能从上游行为自动推导。

### 6.2 登录页确实有独立视觉

原站登录页不是把工作页卡片居中那么简单，以下仅记录事实；是否采用完整装饰由本项目主 Skill 决定。

| 部分 | 浅色 | 普通深色 |
| --- | --- | --- |
| 页面背景 | 135° 渐变：`#eef2ff` → `#fdf2f8` → `#ecfeff` | 25% 20% 处椭圆径向渐变：`#152038` → `#0d1117` |
| 登录卡片 | `rgba(255,255,255,0.72)` | `rgba(28,30,36,0.55)` |
| 自动填充用实底 | `#ffffff` | `#1c1e22` |
| 正文 / 弱字 | 黑色 .88 / 黑色 .55 | 白色 .92 / 白色 .55 |
| 专页强调色 | `#6366f1` | `#3b82f6` |
| 边框 | 白色 .6 | 白色 .1 |

卡片最大宽 400px、20px 圆角、内边距 40px 32px 28px；480px 以下内边距 32px 20px 24px。登录输入和提交按钮使用 AntD `size="large"`（40px 标准控件尺度）。推广 compact 在提交区下方，顶部间距 20px。原站还使用模糊光团、半透明背景和动效，并对 `prefers-reduced-motion` 停止相应动画。不能将上述登录专页的紫色强调色、20px 圆角或玻璃效果扩散为所有业务页的通用规则。

来源：[LoginPage.css](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/pages/login/LoginPage.css#L1)、[登录卡片](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/pages/login/LoginPage.css#L274)、[登录表单](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/frontend/src/pages/login/LoginPage.tsx#L190)。

## 7. 本项目已定的采用规则与上游差异

以下是易造价项目决定，不能写成原站事实；具体适用页面仍由主 Skill、根 `AGENTS.md`、适用的 `CodeX/Rules/` 规则和目标产品 README 判断。

1. **主题首次随系统，只提供浅色和普通深色。** 原站默认首次深色并另有 ultra-dark；本项目不跟随这两点。保留用户后续显式选择，切换时组件、浮层、导航和原生 `color-scheme` 一起更新。
2. **纸面报表固定白底、浅灰表头、黑色正文。** 本项目锁定纸面/正文背景 `#ffffff`、表头背景 `#fafafa`、主标题/表头/正文主文字 `#000000`、网格边线 `#d9d9d9`；这些是本项目采用值，其中表头和边线参考浅色体系，但黑字与固定纸面属于本项目决定。它是独立阅读/打印面，不随工作区深色反转；周边工具栏和导航仍可跟随主题。旧蓝底白字表头不再作为新样式要求；保留专业表式及字号等业务契约。
3. **表格竖向分隔线必须清楚且对齐。** 表头与正文维持同一列边界；不照搬参考站弱化正文列线的呈现。保留“序号”命名、字段语义对齐、足够列宽等工作区约定。
4. **字体与图标按同源参考核验。** 已有图标复用原始 SVG；中文实际字体必须检查，不能以“14px 已相同”替代字形验收。品牌 Logo 使用仓库原件，不按菜单图标规则重画。

## 8. 实施时的最小验收记录

- 记录本页采用的字体、色彩与尺寸 token；区分“上游显式”“依赖默认/算法值”“项目决定”，不混写来源。
- 同一数据样本检查浅深色的正文、次文字、占位、禁用、选中、hover、菜单、表头和边线；透明色在真实背景下检查。
- 中文 Rendered Fonts 与数字、符号检查；导航展开/收起/固定、三点菜单和开关检查；窄屏及键盘焦点可见。
- 有推广位时检查横幅/紧凑布局、品牌比例、真实链接和关闭规则；有报表时分别检查主题外壳和固定白底纸面。
- 未做浏览器实测、中文实际字体核验或特定宿主验证时明确记为未验证，不把本参考文档当成已经验收的证据。

## 9. 资源许可

Ant Design 与上述图标包声明 MIT；实际提取 SVG 时保留对应 MIT 许可及来源、版本。3X-UI 仓库本体 [LICENSE](https://github.com/MHSanaei/3x-ui/blob/608ef4e4010bf83e2e78328e08f77efc051ad4d7/LICENSE) 为 GPLv3。本文件只记录视觉事实；实现时按现有技术栈自行组织，不把 3X-UI 的整段业务 CSS/TSX 原样复制进自有产品。用户截图中的第三方标志与广告仅作视觉参照，不能用作自有产品素材；本 Skill 未附带供产品复用的第三方字体、广告资源或上游实现文件。
