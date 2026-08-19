# EasyHire AI 公众号报告发布 Skill 设计

## 目标

创建可直接激活的 Codex Skill：`$easyhire-wechat-report-publisher`。

该 Skill 将 EasyHire AI 已生成的招聘情报 HTML 报告整理为微信公众号文章包。适用于单篇报告、本周全部报告，以及指定目录内的完整报告。

## 使用方式

典型指令：

```text
用 $easyhire-wechat-report-publisher 把本周生成的所有完整报告整理成公众号文章。
```

也支持：

```text
用 $easyhire-wechat-report-publisher 把这篇医疗出海报告整理成公众号文章。
```

## 输入

- EasyHire AI 单文件 HTML 报告；
- 一个包含多篇 HTML 报告的目录；
- 可选的文章定位、封面要求、是否为引流版或完整版；
- 用户另行提供的二维码、产品截图或封面图。

默认只处理文件名带 `full` 的完整报告。若只有一个版本，则处理用户明确指定的文件。

## 输出

每篇报告生成独立目录：

```text
docs/wechat-articles/<article-slug>/
├── article.md
├── article.html
├── meta.json
├── wechat-copy.html
└── assets/
    ├── 01-key-findings.jpg
    ├── 02-company-ranking.jpg
    └── ...
```

其中：

- `article.md`：可维护的公众号正文源稿；
- `article.html`：微信公众号兼容的内联样式正文；
- `wechat-copy.html`：可复制标题、摘要和带图正文的离线页面；
- `assets/`：从原报告截取的内容插图；
- `meta.json`：标题、作者、摘要、报告周期和源报告路径。

## 工作流程

1. 识别指定报告，排除引流版、重复文件和旧版本。
2. 从报告内嵌数据读取岗位、企业、国家、城市、行业、职位、工作模式、招聘难度和企业扩张信号。
3. 根据报告类型确定公众号选题，不使用简单的统计汇总标题。
4. 生成面向猎头、招聘顾问或出海企业管理者的公众号正文。
5. 从原报告截取 8–10 张核心内容图；有环比数据的周报可增加时间线和趋势图。
6. 将所有图表统一为 EasyHire AI 品牌蓝并转为 JPG。
7. 使用微信公众号兼容主题生成 HTML，并将图片嵌入离线粘贴页。
8. 检查手机端排版、图片加载、标题长度、主题色、禁用话术和复制按钮。
9. 向用户交付各篇 `wechat-copy.html` 链接。

## 内容规则

- 主色固定为 EasyHire AI 品牌蓝 `#3569C8`，辅以白色、浅蓝和中性灰。
- 不混用紫色、绿色、橙色或红色作为主题强调色。
- 每篇文章必须包含行业判断、招聘启示和猎头行动建议。
- 所有结论必须能由报告数据支持。
- 不出现“导出、抓取、采集、数据来源、原始样本、清洗”等表述。
- 不暴露内部字段修正、技术限制或候选人数据处理过程。
- 不把正文写成产品广告；EasyHire AI 只以招聘洞察与文末行动入口出现。
- 截图应优先选择核心发现、市场地图、企业榜、岗位结构、工作模式、行业趋势、订单机会、招聘难度和扩张路线。
- 封面图默认由用户在公众号后台添加，除非用户明确要求生成。

## 公众号边界

Skill 可以生成文章包、打开粘贴页并准备剪贴板内容。

微信公众号后台的粘贴、保存草稿和发布由用户最终确认。若浏览器安全策略不允许自动控制公众号后台，不尝试绕过限制。

## 技能结构

```text
~/.codex/skills/easyhire-wechat-report-publisher/
├── SKILL.md
├── agents/openai.yaml
├── scripts/
│   ├── extract_report_data.py
│   ├── capture_report_charts.js
│   ├── build_copy_page.py
│   └── validate_package.py
└── references/
    ├── brand-and-copy-rules.md
    └── article-structure.md
```

脚本负责可重复、易出错的机械步骤；`SKILL.md` 负责判断报告范围、文章角度、内容质量和发布边界。

## 验收标准

- Codex 能通过 `$easyhire-wechat-report-publisher` 直接识别并激活技能。
- 单篇和批量报告均能生成独立公众号文章包。
- 每篇包含 8–10 张有效图片；趋势周报可超过 10 张。
- 所有图片均可加载，正文在 390px 手机宽度下无横向溢出。
- 标题不超过微信公众号 64 字限制。
- 正文主题色为 `#3569C8`，不存在旧紫色或其他主题色。
- 禁用话术扫描结果为零。
- “复制正文（含图片）”按钮能够成功复制富文本正文。
- Skill 通过 Codex Skill 结构校验。
