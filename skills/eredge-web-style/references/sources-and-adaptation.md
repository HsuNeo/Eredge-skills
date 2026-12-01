# 外部参考与本项目采用决定

取证日期：2026-10-25。本文独立归纳适用于本项目的方法，不是上游 Skill 的完整翻译、安装入口或产品改造记录。仅在核对规则来源、处理冲突或维护规范时读取；日常修改无需访问上游。

## 权威与冻结范围

- 已确认的外观继续以 [视觉基线](visual-baseline.md) 为准：3X-UI `v3.10.2` / `608ef4e4010bf83e2e78328e08f77efc051ad4d7`，AntD 视觉 token 仍取 `6.6.5`。以下较新版本只补充方法，不升级产品依赖或替换已定值。
- 新规范中的具体取舍是本项目决定，见 [共同原则](design-principles.md)。用户当前要求、产品业务契约和宿主行为优先；不因上游有同名组件就改变字段、数据、选择规则或撤销能力。
- 固定源码链接用于复核来源。官方在线文档会变化；这里记录的页面核对日期为上面的取证日期，不声称在线站点永远对应某个源码提交。

## 已核对来源

| 来源 | 固定源码与许可 | 补充文档 |
| --- | --- | --- |
| Impeccable，Skill 声明 `4.7.1` | [`936867543ac2576920d663cc9803597f6044f3ac`](https://github.com/pbakaus/impeccable/tree/936867543ac2576920d663cc9803597f6044f3ac)，[Apache-2.0](https://github.com/pbakaus/impeccable/blob/936867543ac2576920d663cc9803597f6044f3ac/LICENSE) | [模式与维护/重设计区分](https://github.com/pbakaus/impeccable/blob/936867543ac2576920d663cc9803597f6044f3ac/.agents/skills/impeccable/SKILL.md)、[Operate/Read](https://github.com/pbakaus/impeccable/blob/936867543ac2576920d663cc9803597f6044f3ac/.agents/skills/impeccable/reference/operate.md) |
| Ant Design | [`e8d943ce85d0b7b522f47205000fc982f22b5965`](https://github.com/ant-design/ant-design/tree/e8d943ce85d0b7b522f47205000fc982f22b5965)，[MIT](https://github.com/ant-design/ant-design/blob/e8d943ce85d0b7b522f47205000fc982f22b5965/LICENSE) | [表格](https://github.com/ant-design/ant-design/blob/e8d943ce85d0b7b522f47205000fc982f22b5965/components/table/index.en-US.md)、[表单](https://github.com/ant-design/ant-design/blob/e8d943ce85d0b7b522f47205000fc982f22b5965/components/form/index.en-US.md)、[反馈](https://github.com/ant-design/ant-design/blob/e8d943ce85d0b7b522f47205000fc982f22b5965/docs/spec/feedback.en-US.md) |
| Carbon | [`dc9a20d09b1bb936d9ba74e802db696baa75e45c`](https://github.com/carbon-design-system/carbon/tree/dc9a20d09b1bb936d9ba74e802db696baa75e45c)，[Apache-2.0](https://github.com/carbon-design-system/carbon/blob/dc9a20d09b1bb936d9ba74e802db696baa75e45c/LICENSE) | [表格指南](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/guidelines)、[表格无障碍](https://www.carbondesignsystem.com/building-blocks/core/components/data-table/accessibility)，页面标注更新于 2026-09-30 |
| Blueprint | [`37d68787ed8255bff05d4d6cd7d7c10350495295`](https://github.com/palantir/blueprint/tree/37d68787ed8255bff05d4d6cd7d7c10350495295)，[Apache-2.0](https://github.com/palantir/blueprint/blob/37d68787ed8255bff05d4d6cd7d7c10350495295/LICENSE) | [桌面高密度定位](https://github.com/palantir/blueprint/blob/37d68787ed8255bff05d4d6cd7d7c10350495295/README.md)、[交互表格](https://github.com/palantir/blueprint/blob/37d68787ed8255bff05d4d6cd7d7c10350495295/packages/table/src/docs/table.mdx)、[焦点与对比度](https://github.com/palantir/blueprint/blob/37d68787ed8255bff05d4d6cd7d7c10350495295/packages/core/src/docs/accessibility.mdx) |

## 筛选后的方法

| 来源 | 本项目吸收 | 本项目保留或改写 |
| --- | --- | --- |
| Impeccable | 先区分完成任务、阅读和介绍产品三类界面；维护时保留已定风格；将清晰层级、一致状态、删减无效装饰和渲染后复核作为质量检查 | 工作区采用 Operate 的克制原则，允许系统字体和数据密度；阅读页优先正文。动效仅帮助理解变化，尊重减少动态效果设置，不引入登场编排或为求独特更换字体/配色 |
| Ant Design | 按数据关系组织表格、树和表单；搜索、筛选、排序与当前作用范围清楚；字段附近解释错误；等待、成功与失败反馈强度匹配任务 | 不把 React 组件/API 当跨端要求。保留项目已有反馈通道，Office 提示沿用产品规则；简单可见结果不重复弹成功提示 |
| Carbon | 工具栏靠近数据，批量操作针对明确选择；密度有一致的尺度；排序、展开、选择及行内控件具有键盘路径和可感知状态 | 官方表格的 24/32/40/48/64px 是参考档位，不覆盖造价视界报表既定 20/30/44px 或其他已确认紧凑控件。普通数据表不冒充电子表格编辑器 |
| Blueprint | 高密度桌面工作区可采用树、可调分区、上下文菜单、明确焦点和按需渲染；区分查看表格和需要编辑/范围选择的复杂网格 | 它是浏览器中的 React 工具包，不是 Win32/WPF 原生库；只迁移适用的工作方式，不引入整套图标、样式或新的运行环境 |

## 明确不随上游采用

- Ant Design 的[数据展示建议](https://github.com/ant-design/ant-design/blob/e8d943ce85d0b7b522f47205000fc982f22b5965/docs/spec/data-display.en-US.md)提出空单元格显示 `-`；工程报表的未知值按本项目业务契约保持空白，不补 `0`，也不统一替换成 `-`。零值显示开关只影响真实保存的零。
- 外部规范的标题尺寸、品牌主色、图标库、默认留白或控件高度不覆盖已确认的视觉基线；原生端按其 DPI、字体和控件能力映射语义，不照搬 CSS 像素值。
- 不导入 Impeccable 的自动安装器、二进制下载、hooks、风格抽取、强制多代理评审或整套审计存档流程。检查依据是当前任务的实际风险与可用工具，无需为一次小修改创建额外设计文件。
- 官网不机械套工作台导航；工作台不套宣传页大标题、装饰卡片和展示动效。上游组件具备某功能不等于本产品需要新增该功能。

## 许可与后续维护

本次未复制上述项目的程序、完整 Skill、图片或字体，参考链接不构成产品依赖。以后实际提取 SVG、代码或大段文档时，另按对应固定版本保留许可、归属与所需修改说明；Apache-2.0 的 NOTICE 存在时一并处理。品牌标志及字体还须核对各自授权。

更新上游参考前先指出要解决的具体界面问题；保留已确认的项目取舍，核对变化后只更新相关条目，不自动追随上游版本或扩大产品迁移范围。
