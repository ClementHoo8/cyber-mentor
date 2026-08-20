# EasyHire Talent Mapping Report Skill 封装设计

## 目标

将现有的 Excel/CSV 到 EasyHire AI HTML 招聘情报报告能力整理为一个独立、自包含、可迁移的 Codex Skill，并保存到私有 GitHub 仓库 `easyhire-talent-mapping-report`。

Skill 安装后的调用名为 `$easyhire-talent-mapping-report`，与微信公众号和 LinkedIn 发布 Skill 保持独立：

- `$easyhire-talent-mapping-report`：Excel/CSV → HTML 招聘情报报告
- `$easyhire-wechat-report-publisher`：HTML 报告 → 微信公众号稿件
- `$easyhire-linkedin-report-publisher`：HTML 报告 → LinkedIn 发布包

## 输入模式

Skill 自动识别两种表格类型：

1. **人才池模式**：包含姓名、当前公司、职位、地点、经历、教育、LinkedIn 等候选人字段，生成公司分布、区域聚集、职能结构、华人人才、人才流动、代表人才和招聘建议。
2. **招聘市场模式**：包含公司、职位、城市、工作模式、发布时间等岗位字段，生成市场规模、企业榜单、区域需求、岗位标准化、行业趋势、订单机会和猎头 BD 建议。

字段不足或无法确定模式时，先输出缺失字段与映射建议，不虚构数据。

默认规则：每个新 Excel/CSV 都生成一份新的 HTML 报告；只有用户明确要求合并时，才联合多个文件分析。

## 工作流

1. 检查文件结构、工作表、字段、记录质量与可用时间范围。
2. 自动判断人才池模式或招聘市场模式，并建立标准字段映射。
3. 进行公司、职位、地区、职能、任职经历和行业分类标准化。
4. 计算报告需要的聚合结果、百分比、排名、交叉矩阵和流动关系。
5. 必要时使用公开网页研究补充公司分类、产品赛道与市场背景；公开信息与表格证据分开记录。
6. 生成 EasyHire AI 品牌的单文件响应式 HTML，并根据场景输出完整客户版或引流版。
7. 检查数字一致性、禁止话术、图表可读性、移动端布局和本地打开效果。

## 客户版表达规则

- 不出现“抓取”“采集”“导出”“原始样本”“数据来源”“字段限制”“清洗过程”等内部生产话术。
- 不在客户页面暴露本地文件名、电脑路径、LinkedIn Recruiter 操作过程或内部技术实现。
- 默认使用百分比、排名和趋势表达市场结构；只有报告目的需要时才展示绝对人数。
- 结论必须来自表格计算或明确标注的公开研究，不把推断写成已确认事实。
- EasyHire AI 可以作为报告品牌与招聘洞察主体，但不使用空泛产品宣传代替分析。

## HTML 输出

默认生成静态单文件 HTML，支持本地浏览器直接打开及后续部署到官网附属链接。报告应包括：

- 封面和 Executive Readout
- 关键发现与招聘建议
- 市场/人才全景
- 区域聚集与地图表达
- 公司、职能或岗位结构
- 典型公司之间的人才流动或招聘扩张关系
- 目标公司/候选人/订单优先级
- Recruiter Playbook 或 Hiring Recommendations
- EasyHire AI 页尾与客户转化入口（仅在用户要求时）

人才流动图必须展示可识别的典型公司，不能只展示“大厂”“其他长尾”等无法指导招聘的汇总节点。复杂流动图和重点流向拆解采用上下排列，避免横向并列压缩。

## 仓库结构

```text
easyhire-talent-mapping-report/
├── SKILL.md
├── agents/openai.yaml
├── references/
│   ├── data-schema.md
│   ├── talent-mapping-report.md
│   ├── hiring-market-report.md
│   ├── html-report-template.md
│   ├── customer-language.md
│   ├── web-research.md
│   └── quality-checklist.md
├── scripts/
│   ├── inspect_excel.py
│   └── validate_report.py
├── tests/
└── .gitignore
```

`inspect_excel.py` 提供确定性的工作表、字段和模式识别；`validate_report.py` 检查 HTML 输出、禁止话术、本地路径泄露、关键章节和基础响应式要求。分析结论与报告写作由 Codex 按 Skill 规则完成，避免把行业判断硬编码到脚本。

## 安全与仓库边界

GitHub 仓库保持私有。仓库只包含可复用指令、模板、脚本、测试和人工构造的小型测试数据，不包含：

- 客户 Excel/CSV
- 候选人真实姓名、联系方式和 LinkedIn 资料
- 历史客户报告
- 微信二维码、个人头像或客户专属图片
- 本机绝对路径、浏览器登录状态、Cookie 或凭证

## 验证标准

- Skill 官方结构校验通过。
- Excel 检查脚本能够区分人才池与招聘市场两类表格。
- 新 Excel 默认新报告、显式合并才合并的规则有测试覆盖。
- HTML 验证脚本能识别禁止话术、本地路径和关键结构缺失。
- 独立仓库测试全部通过，Git 状态干净，GitHub 默认分支为 `main` 且权限为 Private。
- 从仓库安装后，三个 Skill 均可被独立发现和调用。

## 非目标

- 不在本次封装中自动发布报告到官网。
- 不自动操作 LinkedIn Recruiter、发送消息或消耗账号额度。
- 不把微信公众号或 LinkedIn 发布逻辑复制进本 Skill；这两步由另外两个 Skill 接力完成。
