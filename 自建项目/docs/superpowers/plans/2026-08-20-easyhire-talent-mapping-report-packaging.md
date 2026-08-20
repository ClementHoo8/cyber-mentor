# EasyHire Talent Mapping Report Skill Packaging Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and publish a private, self-contained `$easyhire-talent-mapping-report` skill that turns candidate-pool or hiring-market Excel/CSV files into verified EasyHire AI HTML reports.

**Architecture:** Keep judgment and report composition in concise Skill instructions and focused references. Put deterministic file inspection and HTML policy checks in two dependency-light Python scripts, each driven by behavioral tests. Package in a clean standalone Git repository, then install the verified repository into the local Codex skill directory and archive the superseded skill outside the active skill namespace.

**Tech Stack:** Markdown/YAML skill metadata, Python 3 standard library, optional `openpyxl` for XLSX inspection, `unittest`, static HTML validation, GitHub CLI.

---

### Task 1: Create the standalone skill contract

**Files:**
- Create: `repositories/easyhire-talent-mapping-report/SKILL.md`
- Create: `repositories/easyhire-talent-mapping-report/agents/openai.yaml`
- Create: `repositories/easyhire-talent-mapping-report/references/*.md`
- Create: `repositories/easyhire-talent-mapping-report/.gitignore`
- Test: `repositories/easyhire-talent-mapping-report/tests/test_skill_contract.py`

- [ ] **Step 1: Write failing contract tests**

Assert that the skill has trigger-only frontmatter, documents both input modes, defaults each new file to a new report, requires explicit merge instructions, forbids customer-facing internal production terms, and keeps WeChat/LinkedIn publishing outside its scope.

- [ ] **Step 2: Run the contract tests and verify RED**

Run: `python3 -m unittest tests.test_skill_contract -v`

Expected: failures because the standalone skill files do not exist.

- [ ] **Step 3: Write the minimal skill and references**

Create a concise `SKILL.md` router and focused references for schemas, talent reports, hiring-market reports, customer language, HTML structure, web research, and quality checks. Reuse verified rules from the current skill but remove historical customer assets, weekly-only implementation coupling, and local paths.

- [ ] **Step 4: Run contract tests and verify GREEN**

Run: `python3 -m unittest tests.test_skill_contract -v`

Expected: all contract tests pass.

### Task 2: Implement Excel/CSV inspection

**Files:**
- Create: `repositories/easyhire-talent-mapping-report/scripts/inspect_excel.py`
- Test: `repositories/easyhire-talent-mapping-report/tests/test_inspect_excel.py`

- [ ] **Step 1: Write failing behavior tests**

Use temporary CSV fixtures to verify:

- candidate fields classify as `talent_pool`;
- company/job/location/date fields classify as `hiring_market`;
- insufficient fields classify as `unknown` and list missing field groups;
- one file is treated as one report by default;
- multiple files require `--merge` before returning a combined inspection;
- JSON output contains file, sheet, row, column, mode, field mapping, and warnings.

- [ ] **Step 2: Run inspection tests and verify RED**

Run: `python3 -m unittest tests.test_inspect_excel -v`

Expected: failure because `scripts/inspect_excel.py` is missing.

- [ ] **Step 3: Implement the minimal inspector**

Use `csv` for CSV/TSV and `openpyxl` for XLSX. Normalize multilingual header aliases, score the two supported schemas, reject unsupported extensions, and make multi-file merge explicit through `--merge`.

- [ ] **Step 4: Run inspection tests and verify GREEN**

Run: `python3 -m unittest tests.test_inspect_excel -v`

Expected: all inspection tests pass.

### Task 3: Implement HTML report validation

**Files:**
- Create: `repositories/easyhire-talent-mapping-report/scripts/validate_report.py`
- Test: `repositories/easyhire-talent-mapping-report/tests/test_validate_report.py`

- [ ] **Step 1: Write failing behavior tests**

Build temporary HTML fixtures and verify that the validator reports:

- missing title, viewport, EasyHire AI brand, executive section, analysis section, recommendations, or responsive CSS;
- forbidden production wording in visible customer content;
- leaked `file://`, `/Users/`, Windows user paths, source spreadsheet names, or localhost URLs;
- passing status for a minimal valid customer report;
- machine-readable JSON and `validation.json` output.

- [ ] **Step 2: Run validator tests and verify RED**

Run: `python3 -m unittest tests.test_validate_report -v`

Expected: failure because `scripts/validate_report.py` is missing.

- [ ] **Step 3: Implement the minimal validator**

Use the standard-library HTML parser to evaluate visible text separately from markup, inspect metadata and CSS markers, detect local paths and forbidden phrases, and return non-zero status when errors exist.

- [ ] **Step 4: Run validator tests and verify GREEN**

Run: `python3 -m unittest tests.test_validate_report -v`

Expected: all validator tests pass.

### Task 4: Verify and publish the repository

**Files:**
- Verify: `repositories/easyhire-talent-mapping-report/**`
- Install: `/Users/huzhiyou/.codex/skills/easyhire-talent-mapping-report/**`
- Archive: `/Users/huzhiyou/.codex/skills-archive/frontier-talent-mapping-report-20260820/**`

- [ ] **Step 1: Run all tests and syntax checks**

Run: `python3 -m unittest discover -s tests -p 'test*.py'`, `python3 -m py_compile scripts/*.py`, and the official skill `quick_validate.py`.

Expected: zero failures and a valid skill result.

- [ ] **Step 2: Run end-to-end fixture checks**

Inspect one synthetic talent CSV and one synthetic hiring-market CSV, validate one synthetic customer HTML, and confirm all JSON outputs report the expected mode/status without containing real customer data.

- [ ] **Step 3: Create and push the private GitHub repository**

Initialize `main`, commit only the standalone package, create `clementhu689-a11y/easyhire-talent-mapping-report` with `PRIVATE` visibility, push, and verify remote visibility/default branch.

- [ ] **Step 4: Install and verify exactly three active EasyHire report skills**

Copy the verified repository to `/Users/huzhiyou/.codex/skills/easyhire-talent-mapping-report`, archive the superseded `frontier-talent-mapping-report` outside `.codex/skills`, and verify the active set contains the talent mapping, WeChat, and LinkedIn skills.

### Task 5: Final requirements audit

**Files:**
- Verify: `docs/superpowers/specs/2026-08-20-easyhire-talent-mapping-report-packaging-design.md`
- Verify: `repositories/easyhire-talent-mapping-report/**`

- [ ] **Step 1: Match every design requirement to an artifact or test**

Confirm both data modes, new-file isolation, explicit merge, customer-language rules, report visualization rules, privacy boundaries, independent publishing skills, private repository visibility, and local installation.

- [ ] **Step 2: Re-run fresh verification**

Run the complete test suite, official validator, Git status, GitHub repository query, and active skill listing immediately before reporting completion.
