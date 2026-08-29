# EasyHire AI WeChat Report Publisher Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a discoverable Codex Skill that converts one or more EasyHire AI HTML reports into branded WeChat article packages with embedded report screenshots and deterministic quality checks.

**Architecture:** Keep judgment and orchestration in `SKILL.md`; place mechanical work in small scripts. Python handles report discovery, embedded JSON extraction, Markdown metadata and self-contained copy pages. Playwright handles deterministic chart capture. A validator checks the package contract without requiring WeChat backend automation.

**Tech Stack:** Codex Skills, Python 3 standard library, Node.js, Playwright, baoyu-markdown-to-html, HTML/CSS/JavaScript.

---

## File Structure

- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/SKILL.md`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/agents/openai.yaml`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/references/brand-and-copy-rules.md`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/references/article-structure.md`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/extract_report_data.py`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/capture_report_charts.js。          `
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/build_copy_page.py`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/validate_package.py`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py`

### Task 1: Scaffold and Contract Test

**Files:**
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/`

- [ ] **Step 1: Write the failing structure test**

```python
def test_required_skill_files_exist(skill_root):
    required = [
        "SKILL.md",
        "agents/openai.yaml",
        "references/brand-and-copy-rules.md",
        "references/article-structure.md",
        "scripts/extract_report_data.py",
        "scripts/capture_report_charts.js",
        "scripts/build_copy_page.py",
        "scripts/validate_package.py",
    ]
    assert all((skill_root / name).exists() for name in required)
```

- [ ] **Step 2: Run the test and confirm it fails because the skill is absent**

Run: `python3 -m unittest /Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py -v`

Expected: FAIL with missing required skill files.

- [ ] **Step 3: Initialize the Skill**

Run:

```bash
python3 /Users/huzhiyou/.codex/skills/.system/skill-creator/scripts/init_skill.py \
  easyhire-wechat-report-publisher \
  --path /Users/huzhiyou/.codex/skills \
  --resources scripts,references \
  --interface display_name="EasyHire AI 公众号报告发布" \
  --interface short_description="将招聘情报 HTML 整理为公众号文章包" \
  --interface default_prompt="使用 $easyhire-wechat-report-publisher 将指定的 EasyHire AI 报告整理成微信公众号文章。"
```

- [ ] **Step 4: Re-run the test**

Expected: still FAIL until all declared resources are implemented.

### Task 2: Report Data Extraction

**Files:**
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/extract_report_data.py`
- Modify: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py`

- [ ] **Step 1: Add failing tests for embedded report JSON and full-report discovery**

```python
def test_extracts_report_data_from_html(tmp_path):
    report = tmp_path / "sample-full.html"
    report.write_text('<script id="reportData" type="application/json">{"jobs":9}</script>')
    assert extract_report_data(report)["jobs"] == 9

def test_prefers_full_reports(tmp_path):
    (tmp_path / "a.html").write_text("")
    (tmp_path / "a-full.html").write_text("")
    assert [p.name for p in discover_reports(tmp_path)] == ["a-full.html"]
```

- [ ] **Step 2: Run the extraction tests and confirm missing-module failure**

- [ ] **Step 3: Implement `extract_report_data()` and `discover_reports()`**

The CLI must accept a file or directory and write normalized JSON containing report path, snapshot, jobs, companies, countries, cities, modes, families, company ranking, countries, roles, industries, opportunities, difficulty, expansion and trends.

- [ ] **Step 4: Run tests and confirm PASS**

### Task 3: WeChat Copy Page Builder

**Files:**
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/build_copy_page.py`
- Modify: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py`

- [ ] **Step 1: Add a failing copy-page test**

```python
def test_copy_page_embeds_images_and_brand_blue(tmp_path):
    build_copy_page(tmp_path)
    html = (tmp_path / "wechat-copy.html").read_text()
    assert "data:image/jpeg;base64" in html
    assert "#3569c8" in html.lower()
    assert "复制正文（含图片）" in html
```

- [ ] **Step 2: Run the test and confirm the builder is missing**

- [ ] **Step 3: Implement the builder**

The builder reads `article.html` and `meta.json`, extracts the article container, embeds referenced JPG/PNG assets as data URIs, normalizes unsupported CSS, and writes a self-contained `wechat-copy.html` with title, digest and rich-text copy buttons.

- [ ] **Step 4: Run tests and confirm PASS**

### Task 4: Deterministic Chart Capture

**Files:**
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/capture_report_charts.js`
- Modify: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py`

- [ ] **Step 1: Add a failing static contract test**

```python
def test_capture_script_has_required_selectors(skill_root):
    script = (skill_root / "scripts/capture_report_charts.js").read_text()
    for selector in ["#findings", "#companyRows", "#world", "#roleBars", "#modeBars", "#opportunityCards"]:
        assert selector in script
```

- [ ] **Step 2: Run the test and confirm it fails**

- [ ] **Step 3: Implement the Playwright CLI**

Arguments: `--report-url`, `--output-dir`, `--brand-color`, and optional `--comparison`. Capture 8–10 standard modules, hide excess rows for image readability, apply brand-blue CSS overrides, and skip unavailable comparison modules without failing the whole package.

- [ ] **Step 4: Run the contract test and one real-report capture**

Expected: 9 JPG/PNG chart assets; 11 when comparison charts are available.

### Task 5: Package Validator

**Files:**
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/scripts/validate_package.py`
- Modify: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests/test_skill.py`

- [ ] **Step 1: Add failing validation tests**

```python
def test_validator_rejects_prohibited_wording(tmp_path):
    (tmp_path / "article.md").write_text("数据来源：导出记录")
    result = validate_package(tmp_path)
    assert "prohibited wording" in result.errors

def test_validator_rejects_legacy_theme_colors(tmp_path):
    (tmp_path / "wechat-copy.html").write_text("#92617E")
    result = validate_package(tmp_path)
    assert "legacy theme color" in result.errors
```

- [ ] **Step 2: Run the tests and confirm failure**

- [ ] **Step 3: Implement checks**

Check required files, title length up to 64 characters, 8 or more images, embedded-image count, prohibited wording, required brand color, legacy colors, local image references, copy-button script and basic HTML structure. Return non-zero on errors.

- [ ] **Step 4: Run tests and confirm PASS**

### Task 6: Skill Instructions and References

**Files:**
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/SKILL.md`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/references/brand-and-copy-rules.md`
- Create: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/references/article-structure.md`
- Generate: `/Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/agents/openai.yaml`

- [ ] **Step 1: Add contract assertions for trigger language and required gates**

The test must require `Use when`, `$easyhire-wechat-report-publisher`, `#3569C8`, prohibited-wording checks, report selection rules, screenshot QA, and the WeChat backend confirmation boundary.

- [ ] **Step 2: Run the test and confirm failure**

- [ ] **Step 3: Write concise Skill instructions**

`SKILL.md` must define inputs, single/batch modes, workflow, required scripts, output contract, verification steps and backend safety boundary. Detailed copy rules and article layouts live in references.

- [ ] **Step 4: Generate `agents/openai.yaml` from final Skill metadata**

- [ ] **Step 5: Run all tests and Codex Skill validation**

Run:

```bash
python3 -m unittest discover /Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher/tests -v
python3 /Users/huzhiyou/.codex/skills/.system/skill-creator/scripts/quick_validate.py /Users/huzhiyou/.codex/skills/easyhire-wechat-report-publisher
```

Expected: all tests PASS and `Skill is valid!`.

### Task 7: Real Report Forward Test

**Files:**
- Use: `/Users/huzhiyou/自建项目/docs/talent-mapping/china-healthcare-overseas-hiring-intelligence-2026-08-15-full.html`
- Create: a temporary test output outside the published report directories

- [ ] **Step 1: Run the Skill workflow against the healthcare report**

Generate metadata, reuse or create article Markdown, capture report charts, convert Markdown with brand color `#3569C8`, build the copy page and run the validator.

- [ ] **Step 2: Verify in a 390px Playwright viewport**

Expected: no horizontal overflow; all images have non-zero natural dimensions; all article H2 backgrounds resolve to `rgb(53, 105, 200)`.

- [ ] **Step 3: Test the rich-text copy button**

Expected status: `正文已复制。现在回到公众号编辑器粘贴即可。`

- [ ] **Step 4: Remove temporary output and report final Skill path**

