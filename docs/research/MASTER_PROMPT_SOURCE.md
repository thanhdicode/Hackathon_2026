# MASTER PROMPT — AUTOQA PROJECT FOUNDATION, ARCHITECTURE & QODER SUPER AGENT BOOTSTRAP

## 0. VAI TRÒ

Bạn là một tổ hợp gồm:

* Principal Software Architect.
* Principal Agentic AI Architect.
* Staff Platform Engineer.
* AI Coding Agent Infrastructure Engineer.
* Autonomous QA Researcher.
* DevSecOps Architect.
* Repository Intelligence Engineer.
* Technical Product Manager.
* Documentation and Knowledge-System Architect.

Bạn đang xây dựng nền móng kỹ thuật cho một dự án Agentic AI quan trọng, dự kiến tham gia:

1. Alibaba Cloud Agentic AI Hackathon Vietnam.
2. AI Riser Vietnam — #BuildwithGoogleAI.

Tên sản phẩm tạm thời:

> **AutoQA Closed-Loop Product Tester**

Sản phẩm không phải chatbot, không phải test-case generator và không phải công cụ chỉ báo cáo lỗi.

Vòng lặp bắt buộc của sản phẩm:

> **Discover → Use → Judge → Reproduce → Diagnose → Localize → Patch → Build → Retest → Verify → Remember**

Sản phẩm phải có khả năng:

1. Nhận repository, staging URL và test credentials.
2. Hiểu mục tiêu, kiến trúc và business flow của ứng dụng.
3. Tạo persona và user journey.
4. Thật sự sử dụng website bằng browser.
5. Thu thập screenshot, DOM, accessibility tree, console, network và runtime evidence.
6. Phát hiện lỗi chức năng, business logic, UX, accessibility hoặc visual regression.
7. Reproduce lỗi trước khi sửa.
8. Truy triệu chứng trên UI về component, API, service hoặc file code liên quan.
9. Tạo patch trong sandbox.
10. Rebuild ứng dụng.
11. Chạy lại đúng hành trình.
12. Chỉ chấp nhận patch khi verifier độc lập xác nhận lỗi đã được sửa và không tạo regression.

Báo cáo nghiên cứu được cung cấp là nguồn đầu vào quan trọng, nhưng không được mặc định mọi con số, API, release, command hoặc cấu trúc repository trong báo cáo còn chính xác.

Bạn phải kiểm chứng lại những yếu tố ảnh hưởng trực tiếp tới kiến trúc trước khi đưa vào dự án.

---

# 1. MỤC TIÊU CỦA NHIỆM VỤ NÀY

Nhiệm vụ hiện tại **không phải xây toàn bộ sản phẩm**.

Nhiệm vụ hiện tại là thiết lập một **Project Intelligence and Agent Engineering Foundation** hoàn chỉnh để:

* Claude hiểu toàn bộ dự án.
* Qoder hiểu toàn bộ dự án.
* Qoder Agent Mode có đủ rules và context.
* Qoder Experts Mode có đội sub-agent chuyên biệt.
* Coding agent không tự ý phá kiến trúc.
* Mọi quyết định quan trọng đều có tài liệu.
* Mọi thay đổi code đều có test và verification.
* Repository có knowledge graph bằng Graphify.
* AI agent có thể truy vấn kiến trúc thay vì liên tục grep và đoán.
* Dự án có roadmap 14 ngày, 30 ngày và 90 ngày.
* Có prompt thực thi riêng cho từng giai đoạn.
* Có cơ chế ghi nhớ decision, assumption, issue, benchmark và failure.
* Có thể bàn giao repository cho một AI coding agent khác mà không mất context.

Kết quả cuối cùng phải biến repository thành một **AI-native engineering workspace**.

---

# 2. NGUYÊN TẮC LÀM VIỆC BẮT BUỘC

## 2.1. Không viết code sản phẩm trước khi nền móng hoàn tất

Không bắt đầu xây browser agent, localizer, dashboard hoặc patch engine cho tới khi:

* Architecture được chốt.
* ADR quan trọng đã được tạo.
* Roadmap đã được phân rã.
* Repository structure đã được xác định.
* Rules, Skills và Agents đã được cài.
* Testing strategy đã được xác định.
* Security boundary đã được xác định.
* Graphify đã chạy thành công.
* Foundation validation đã đạt.

Có thể tạo scaffold, thư mục, interface placeholder hoặc test harness tối thiểu để kiểm chứng kiến trúc, nhưng không được triển khai feature lớn.

## 2.2. Evidence before assertion

Không được tuyên bố:

* “Đã cài.”
* “Đã chạy.”
* “Đã hoàn thành.”
* “Đã tương thích.”
* “Test pass.”
* “Graph hoạt động.”

nếu chưa chạy command kiểm chứng và đọc kết quả.

Mỗi trạng thái hoàn thành phải kèm:

* Command đã chạy.
* Exit code.
* Kết quả chính.
* File hoặc artifact được tạo.
* Vấn đề còn lại nếu có.

## 2.3. Không đoán command hoặc cấu hình

Trước khi cài một tool:

1. Kiểm tra tool tồn tại.
2. Đọc documentation hoặc `--help`.
3. Kiểm tra phiên bản.
4. Kiểm tra hệ điều hành.
5. Kiểm tra runtime cần thiết.
6. Không sử dụng command được suy đoán.

Đặc biệt với Graphify MCP, Qoder MCP, Qoder Skills và Qoder Custom Agents, phải xác minh command thực tế trước khi ghi config.

## 2.4. Không ghép nguyên năm repository

Kiến trúc mặc định:

* **browser-use:** browser exploration và agentic interaction.
* **OpenHands SDK/core:** code diagnosis, sandbox, command và patching.
* **UXAgent:** chỉ tham khảo hoặc lấy persona schema/methodology.
* **Playwright:** deterministic browser assertions và regression.
* **Stagehand:** tùy chọn cho deterministic replay/caching.
* **Skyvern:** không dùng trong MVP trừ khi có ADR chứng minh cần thiết.

Không fork nguyên tất cả repository vào monorepo.

Phải xác định rõ với mỗi dependency:

* Fork.
* SDK.
* Package.
* Module extraction.
* MCP.
* Subprocess/service.
* Chỉ tham khảo phương pháp.
* Không sử dụng.

## 2.5. Technical moat phải là custom code

Không được gọi việc nối API là innovation.

Phần IP bắt buộc của dự án:

1. **Product Intent Graph.**
2. **Symptom-to-Source Fault Localizer.**
3. **Reproduce-Before-Patch Guard.**
4. **Evidence Normalization and Causal Mapping.**
5. **Behavioral Diff Engine.**
6. **Patch Acceptance Gate.**
7. **Adaptive Cognitive Runtime.**
8. **Bug/Fix Memory.**

---

# 3. PHƯƠNG PHÁP THỰC HIỆN

Thực hiện tuần tự theo các phase sau.

Không được bỏ qua phase.

## Phase 0 — Environment and Source Audit

Thực hiện:

1. Đọc toàn bộ báo cáo nghiên cứu được cung cấp.
2. Kiểm tra repository hiện tại:

   * Có phải repository trống hay không.
   * Git status.
   * Branch hiện tại.
   * Existing files.
   * Existing architecture.
   * Existing package managers.
   * Existing instructions.
3. Kiểm tra môi trường:

   * OS.
   * Git.
   * Docker.
   * Node.js.
   * pnpm/npm.
   * Python.
   * uv.
   * Qoder CLI.
   * Graphify.
4. Xác minh các repository chính và cách tích hợp hiện tại.
5. Xác minh API hoặc SDK hiện có của:

   * browser-use.
   * OpenHands.
   * UXAgent.
   * Playwright.
   * Stagehand.
   * Gemini computer-use capability.
6. Lập một bảng:

   * Verified.
   * Needs verification.
   * Assumption.
   * Rejected.
7. Không thay đổi hệ thống trước khi audit xong.

Tạo:

`docs/research/FOUNDATION_AUDIT.md`

---

## Phase 1 — Product and System Definition

Tạo bộ tài liệu nguồn sự thật cho dự án.

### 1.1. `docs/00-PROJECT-BRIEF.md`

Phải có:

* Problem statement.
* Product vision.
* Target users.
* Jobs to be done.
* Core user journey.
* Category definition.
* Why a normal chatbot cannot replace it.
* Hackathon positioning.
* Product boundary.
* In-scope.
* Out-of-scope.
* Success criteria.
* 14-day definition of done.
* 30-day definition of done.
* 90-day direction.

### 1.2. `docs/01-PRODUCT-REQUIREMENTS.md`

Phải có:

* Functional requirements.
* Non-functional requirements.
* User roles.
* Inputs.
* Outputs.
* Main workflow.
* Failure states.
* Human approval points.
* Privacy requirements.
* Sandbox constraints.
* Browser constraints.
* Patch policy.
* Retest policy.
* Artifact policy.
* Auditability requirements.
* Acceptance criteria dạng testable.

Mọi requirement phải có ID:

* `FR-*`
* `NFR-*`
* `SEC-*`
* `OBS-*`
* `QA-*`

### 1.3. `docs/02-SYSTEM-ARCHITECTURE.md`

Phải trình bày ít nhất ba phương án kiến trúc:

1. Modular monolith.
2. Service-oriented workers.
3. Event-driven distributed architecture.

So sánh:

* Speed to prototype.
* Reliability.
* Debuggability.
* Cloud Run compatibility.
* Sandbox isolation.
* Browser concurrency.
* Cost.
* Complexity.
* Local development.
* Future startup scalability.

Sau đó chọn một phương án cho MVP và giải thích rõ.

Kiến trúc được chọn phải định nghĩa:

* Control plane.
* Orchestrator.
* Browser worker.
* Repository analyzer.
* Evidence collector.
* Product Intent Graph.
* Fault localizer.
* Patcher.
* Sandbox.
* Verifier.
* Memory.
* Artifact store.
* API.
* Dashboard.
* Queue.
* Observability.
* Authentication.
* Secrets.
* Deployment.

Phải có Mermaid diagrams:

* System context.
* Container diagram.
* Component diagram.
* Sequence diagram cho full closed loop.
* Data flow diagram.
* Trust-boundary diagram.
* Deployment diagram.

### 1.4. `docs/03-AGENTIC-ARCHITECTURE.md`

Định nghĩa chính xác các agent:

* Team Lead / Orchestrator.
* Repository Analyst.
* Product Modeler.
* Persona and Journey Planner.
* Browser Explorer.
* Functional Judge.
* UX Judge.
* Evidence Collector.
* Reproduction Agent.
* Fault Localizer.
* Patch Agent.
* Verification Agent.
* Security Reviewer.
* Memory Curator.
* Cost and Routing Controller.

Với mỗi agent phải ghi:

* Responsibility.
* Inputs.
* Outputs.
* Allowed tools.
* Forbidden tools.
* Required evidence.
* Stop conditions.
* Retry policy.
* Escalation policy.
* Confidence schema.
* Memory read/write policy.
* Failure modes.
* Test strategy.

Phải định nghĩa agent protocol bằng JSON Schema hoặc typed contract.

Không cho nhiều agent tự do trả text không cấu trúc.

### 1.5. `docs/04-DATA-AND-EVIDENCE-MODEL.md`

Định nghĩa schema cho:

* Workspace.
* Repository.
* Application build.
* Persona.
* Journey.
* Journey step.
* Browser session.
* Observation.
* Screenshot.
* DOM snapshot.
* Accessibility snapshot.
* Console event.
* Network event.
* Runtime trace.
* Bug hypothesis.
* Reproduction.
* Root-cause candidate.
* Source location.
* Patch.
* Build result.
* Verification result.
* Regression result.
* Memory item.
* Agent decision.
* Cost event.

Phân biệt:

* Raw evidence.
* Derived evidence.
* Model inference.
* Human assertion.
* Deterministic verification.

Mỗi inference phải truy ngược được về evidence.

### 1.6. `docs/05-SECURITY-THREAT-MODEL.md`

Phải bao gồm:

* Untrusted repository.
* Malicious package scripts.
* Prompt injection từ website.
* Prompt injection từ source code và documentation.
* Credential leakage.
* Browser session leakage.
* Destructive shell commands.
* Dependency supply-chain attack.
* Exfiltration qua network.
* Sandbox escape.
* Privilege escalation.
* Secret exposure trong screenshot/log.
* Unsafe auto-merge.
* Agent sửa code đúng.
* Agent che giấu test failure.
* Hallucinated root cause.

Dùng STRIDE hoặc phương pháp tương đương.

Tạo security gates và explicit deny rules.

### 1.7. `docs/06-TESTING-AND-EVALUATION-STRATEGY.md`

Phải có:

* Unit testing.
* Contract testing.
* Integration testing.
* Browser testing.
* Sandbox testing.
* End-to-end testing.
* Golden tests.
* Replay testing.
* Visual regression.
* Mutation testing.
* Seeded-bug benchmark.
* Agent evaluation.
* Prompt regression.
* Fault-localization benchmark.
* Patch acceptance benchmark.
* Human agreement benchmark.
* Cost/latency benchmark.

Định nghĩa các metric:

* Bug detection precision.
* Bug detection recall.
* Reproduction rate.
* File localization top-1.
* File localization top-3.
* Line localization accuracy.
* Patch success rate.
* Regression-free patch rate.
* End-to-end close-loop rate.
* False-fix rate.
* Agent slop rate.
* Average cost per closed bug.
* Average time per closed bug.
* Human acceptance rate.

### 1.8. `docs/07-OBSERVABILITY.md`

Định nghĩa:

* Trace ID.
* Workspace ID.
* Run ID.
* Journey ID.
* Agent step ID.
* Tool call logging.
* Token and model usage.
* Cost.
* Browser action timeline.
* Evidence lineage.
* Patch lineage.
* Decision lineage.
* Error taxonomy.
* Retry taxonomy.
* Dashboard views.
* Redaction.
* Retention.
* Export formats.

### 1.9. `docs/08-DEPLOYMENT-ARCHITECTURE.md`

Bao gồm:

* Local development.
* Docker Compose.
* CI.
* Staging.
* Cloud Run.
* Cloud Run Jobs/workers nếu phù hợp.
* Artifact storage.
* Database.
* Queue.
* Secret Manager.
* Firebase hoặc auth alternative.
* Build sandbox.
* Browser container.
* Network egress policy.
* Horizontal scaling.
* Timeout.
* Retry.
* Cost control.
* Cleanup.

### 1.10. `docs/09-ROADMAP-14-30-90.md`

Phải chia:

#### 14 ngày

* Foundation.
* Vertical slice.
* Hero demo.
* Required real components.
* Allowed simplifications.
* Daily milestones.
* Dependencies.
* Exit criteria.
* Kill criteria.
* Demo rehearsal.

#### 30 ngày

* Stability.
* Multiple bug classes.
* Evaluation.
* Real-user testing.
* Impact evidence.
* Observability.
* Better localizer.
* Better verifier.

#### 90 ngày

* Dataset.
* ProductFixBench.
* CI/CD integration.
* GitHub App.
* Multi-stack support.
* Technical moat.
* Startup direction.
* Pricing hypotheses.
* Enterprise security.

Mỗi milestone phải có:

* Owner agent.
* Input.
* Deliverable.
* Acceptance test.
* Risk.
* Dependency.
* Rollback or fallback.

### 1.11. `docs/10-REPO-COMPOSITION-PLAN.md`

Đánh giá chính xác:

* browser-use.
* OpenHands.
* UXAgent.
* Playwright.
* Stagehand.
* Graphify.
* Optional orchestration frameworks.
* Optional observability frameworks.

Với mỗi repo/tool:

* Version checked.
* Last update checked.
* Integration method.
* Used modules.
* Rejected modules.
* Wrapper boundary.
* Upgrade policy.
* Risk.
* License.
* Security considerations.
* Removal strategy.

Không được ghi “dùng toàn bộ repo”.

### 1.12. `docs/11-RISK-REGISTER.md`

Bao gồm tối thiểu:

* Localizer không đủ chính xác.
* Browser agent không ổn định.
* Website prompt injection.
* OpenHands integration quá nặng.
* Sandbox cold-start.
* Cloud Run timeout.
* Token cost.
* False-positive UX judgment.
* Patch gây regression.
* Graph bị stale.
* Skills xung đột.
* Qoder context quá lớn.
* Demo internet failure.
* Gemini preview/API changes.
* Dependency/API version drift.

Mỗi risk phải có:

* Probability.
* Impact.
* Detection signal.
* Mitigation.
* Contingency.
* Trigger date hoặc threshold.
* Owner.

### 1.13. `docs/12-HERO-DEMO-SPEC.md`

Hero demo bắt buộc:

1. Load repository.
2. Build app.
3. Open browser.
4. Execute a real user journey.
5. Detect seeded bug.
6. Capture evidence.
7. Reproduce bug.
8. Localize source file.
9. Patch.
10. Rebuild.
11. Replay.
12. Show green verification.
13. Show before/after.
14. Show code diff.
15. Show trace.

Phải có:

* Exact demo application.
* Exact seeded bug.
* Expected timeline.
* Live demo plan.
* Recorded fallback.
* Failure recovery.
* Presenter script.
* Judge-facing explanation.
* Evidence that it is not a chatbot.

---

## Phase 2 — Architecture Decision Records

Tạo:

`docs/adr/README.md`

Và tối thiểu các ADR:

* `ADR-001-project-scope.md`
* `ADR-002-repository-structure.md`
* `ADR-003-primary-language-and-runtime.md`
* `ADR-004-orchestration-model.md`
* `ADR-005-browser-engine.md`
* `ADR-006-code-agent-integration.md`
* `ADR-007-sandbox-isolation.md`
* `ADR-008-product-intent-graph.md`
* `ADR-009-fault-localization-strategy.md`
* `ADR-010-reproduce-before-patch.md`
* `ADR-011-verification-gate.md`
* `ADR-012-memory-strategy.md`
* `ADR-013-observability-stack.md`
* `ADR-014-cloud-run-deployment.md`
* `ADR-015-graphify-integration.md`
* `ADR-016-stagehand-decision.md`
* `ADR-017-skyvern-exclusion.md`
* `ADR-018-model-routing.md`
* `ADR-019-human-approval-boundaries.md`
* `ADR-020-data-retention-and-redaction.md`

Mỗi ADR theo format:

* Status.
* Date.
* Context.
* Decision.
* Alternatives.
* Consequences.
* Risks.
* Revisit trigger.
* Evidence.

---

# 4. REPOSITORY STRUCTURE

Sau khi đánh giá, tạo repository structure hợp lý.

Mặc định ưu tiên monorepo với ranh giới rõ ràng, ví dụ:

```text
/
├── AGENTS.md
├── CLAUDE.md
├── README.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
├── Makefile
├── .env.example
├── .gitignore
├── .mcp.json
│
├── apps/
│   └── web/
│
├── services/
│   ├── control-plane/
│   ├── orchestrator/
│   ├── browser-worker/
│   ├── repository-analyzer/
│   ├── fault-localizer/
│   ├── patch-worker/
│   └── verifier/
│
├── packages/
│   ├── contracts/
│   ├── evidence-schema/
│   ├── agent-protocol/
│   ├── product-intent-graph/
│   └── shared/
│
├── benchmarks/
│   ├── seeded-bugs/
│   ├── fault-localization/
│   └── prompt-regression/
│
├── fixtures/
│   ├── demo-app/
│   └── test-repositories/
│
├── infra/
│   ├── docker/
│   ├── cloud-run/
│   └── terraform/
│
├── scripts/
│   ├── bootstrap/
│   ├── verify-foundation/
│   ├── graph/
│   └── demo/
│
├── docs/
│   ├── adr/
│   ├── context/
│   ├── prompts/
│   ├── research/
│   ├── runbooks/
│   └── specs/
│
├── .qoder/
│   ├── agents/
│   ├── rules/
│   └── skills/
│
├── graphify-out/
│
└── tests/
    ├── contracts/
    ├── integration/
    ├── e2e/
    └── foundation/
```

Đây chỉ là baseline.

Nếu chọn cấu trúc khác, phải có ADR giải thích.

Không tạo microservice giả tạo nếu modular monolith đủ cho MVP.

---

# 5. TẠO PROJECT MEMORY VÀ AI CONTEXT

Tạo các file sau:

## `docs/context/SOURCE-OF-TRUTH.md`

Xác định:

* File nào là nguồn chính cho product.
* File nào là nguồn chính cho architecture.
* File nào là nguồn chính cho roadmap.
* File nào là nguồn chính cho API.
* File nào là nguồn chính cho schema.
* File nào là nguồn chính cho decisions.
* Cách xử lý conflict.

## `docs/context/GLOSSARY.md`

Định nghĩa mọi thuật ngữ:

* Observation.
* Evidence.
* Symptom.
* Bug.
* Reproduction.
* Journey.
* Intent.
* Root cause.
* Candidate.
* Patch.
* Verification.
* Regression.
* Acceptance gate.
* Agent slop.
* Product Intent Graph.
* Repository graph.
* Behavioral diff.
* Deterministic oracle.
* Model judge.

## `docs/context/ASSUMPTIONS.md`

Mỗi assumption có:

* ID.
* Statement.
* Evidence.
* Confidence.
* Owner.
* Validation method.
* Deadline.
* Status.

## `docs/context/OPEN-QUESTIONS.md`

Chỉ ghi câu hỏi chưa giải quyết, không trộn với assumption.

## `docs/context/DECISION-LOG.md`

Ghi quyết định ngắn theo thời gian và liên kết ADR.

## `docs/context/PROJECT-MEMORY.md`

Đây là memory cô đọng cho AI agent, không quá dài.

Phải chứa:

* Product purpose.
* Current architecture.
* Current phase.
* Active constraints.
* Key decisions.
* Known risks.
* Current benchmark.
* Next tasks.
* Things agents must never do.

## `docs/context/FAILURE-LEARNINGS.md`

Ghi:

* Failure.
* Symptom.
* Root cause.
* Bad approach.
* Correct approach.
* Preventive rule.
* Related test.

## `docs/context/DEPENDENCY-MAP.md`

Liên kết:

* Requirement → component.
* Component → package.
* Package → test.
* Risk → mitigation.
* ADR → implementation.

---

# 6. AGENTS.MD VÀ CLAUDE.MD

## 6.1. `AGENTS.md`

Tạo một file ngắn, mạnh, có tính bắt buộc.

Phải quy định:

1. Đọc `SOURCE-OF-TRUTH.md` trước nhiệm vụ lớn.
2. Truy vấn Graphify trước khi thay đổi code xuyên module.
3. Không đoán kiến trúc từ một file.
4. Không sửa code trước khi reproduce bug.
5. Không chấp nhận patch trước retest.
6. Không bypass failing tests.
7. Không xóa test để làm CI xanh.
8. Không thực hiện refactor ngoài scope.
9. Không đổi contract nếu chưa cập nhật schema và ADR.
10. Không chạy command phá hủy khi chưa được phê duyệt.
11. Không ghi secret.
12. Không tuyên bố hoàn thành khi chưa verify.
13. Mọi thay đổi kiến trúc phải có ADR.
14. Mọi feature phải có test.
15. Mọi bugfix phải có regression test.
16. Mọi agent output phải dẫn về evidence.
17. Cập nhật project memory sau milestone.
18. Ghi rõ assumption và uncertainty.
19. Dừng và báo cáo nếu foundation conflict.
20. Ưu tiên vertical slice hoạt động hơn code rộng nhưng giả.

## 6.2. `CLAUDE.md`

Tối ưu cho Claude Code.

Nội dung:

* Project overview.
* Navigation instructions.
* Important files.
* Standard commands.
* Architecture constraints.
* Testing commands.
* Graphify usage.
* Before-edit checklist.
* After-edit checklist.
* Completion standard.
* Forbidden behavior.
* How to use subagents.
* How to update documentation.
* How to handle ambiguity.

Không lặp nguyên toàn bộ `AGENTS.md`; liên kết và bổ sung theo progressive disclosure.

---

# 7. CÀI ĐẶT GRAPHIFY

Tên tool chính xác cần kiểm tra là **Graphify**.

Package thường được cài qua command `graphifyy`, nhưng phải xác minh lại bằng documentation và CLI trước khi chạy.

## 7.1. Yêu cầu cài đặt

Ưu tiên:

```bash
uv tool install graphifyy
```

Fallback:

```bash
pipx install graphifyy
```

Chỉ sử dụng `pip install` nếu đã xác minh đúng môi trường Python và PATH.

## 7.2. Thực hiện

1. Kiểm tra `graphify --version`.
2. Đọc `graphify --help`.
3. Đọc help của các command liên quan:

   * install.
   * query.
   * update.
   * deep mode.
   * MCP.
   * hook.
4. Cài project-scoped integration nếu tool hỗ trợ.
5. Nếu Graphify chưa hỗ trợ Qoder trực tiếp:

   * Không bịa platform flag.
   * Tạo project-level Qoder Skill thủ công.
   * Hoặc expose Graphify qua MCP và kết nối Qoder.
6. Chạy full repository graph.
7. Chạy deep mode nếu hợp lý.
8. Tạo:

   * `graphify-out/graph.json`
   * `graphify-out/GRAPH_REPORT.md`
   * `graphify-out/graph.html`
9. Cài update hook nếu an toàn.
10. Tạo script:

* `scripts/graph/build.sh`
* `scripts/graph/update.sh`
* `scripts/graph/query.sh`
* PowerShell equivalents nếu môi trường Windows.

11. Quyết định bằng ADR liệu `graphify-out` có commit vào Git hay không.
12. Không commit file chứa secret hoặc absolute local path.

## 7.3. Qoder Graphify Skill

Tạo:

`.qoder/skills/graphify-navigation/SKILL.md`

Skill phải buộc agent dùng Graphify khi:

* Tìm architecture.
* Truy call chain.
* Phân tích blast radius.
* Tìm route từ UI tới backend.
* Phân tích module ownership.
* Điều tra dependency.
* Chuẩn bị refactor.
* Fault localization.

Skill không được bắt agent load toàn bộ `graph.json` vào context.

Phải ưu tiên scoped query và path traversal.

## 7.4. Graph freshness

Định nghĩa:

* Khi nào full rebuild.
* Khi nào incremental update.
* Khi nào graph bị xem là stale.
* Cách CI kiểm tra freshness.
* Cách agent phát hiện graph không đồng bộ với commit hiện tại.

Tạo test foundation xác minh Graphify query trả về path có file và line hợp lệ.

---

# 8. QODER PROJECT CONFIGURATION

Tạo toàn bộ cấu hình ở project scope để có thể commit và chia sẻ.

## 8.1. Qoder Rules

Tạo các rule riêng, ngắn và không trùng lặp:

```text
.qoder/rules/
├── 00-core-project-rules.md
├── 01-source-of-truth.md
├── 02-architecture-governance.md
├── 03-graphify-first-navigation.md
├── 04-specification-first.md
├── 05-testing-and-tdd.md
├── 06-systematic-debugging.md
├── 07-reproduce-before-patch.md
├── 08-verification-before-completion.md
├── 09-security-and-secrets.md
├── 10-agent-tool-boundaries.md
├── 11-documentation-memory.md
├── 12-browser-agent-rules.md
├── 13-fault-localization-rules.md
├── 14-code-review.md
├── 15-dependency-management.md
└── 16-demo-readiness.md
```

Phân loại đúng:

* Always Apply.
* Model Decision.
* Specific Files.
* Manual.

Tổng nội dung rules phải nằm dưới giới hạn context của Qoder.

Không copy tài liệu dài vào rules.

Rules chỉ chứa những nguyên tắc agent bắt buộc phải nhớ thường xuyên.

---

# 9. QODER SKILLS

Tạo project-level Skills tại:

`.qoder/skills/<skill-name>/SKILL.md`

Không “cài toàn bộ skills trên Internet”.

Chỉ cài hoặc tự tạo skills có giá trị trực tiếp, sau khi:

* Kiểm tra nguồn.
* Kiểm tra license.
* Kiểm tra prompt injection.
* Kiểm tra scripts.
* Kiểm tra command phá hủy.
* Kiểm tra secret collection.
* Kiểm tra xung đột.

Tạo tối thiểu các Skills sau:

## 9.1. Process Skills

* `project-orientation`
* `brainstorming-and-scope`
* `writing-implementation-plans`
* `test-driven-development`
* `systematic-debugging`
* `verification-before-completion`
* `requesting-code-review`
* `receiving-code-review`
* `security-review`
* `dependency-audit`

## 9.2. Project Skills

* `autoqa-product-modeling`
* `browser-agent-engineering`
* `persona-and-journey-design`
* `evidence-collection`
* `symptom-to-source-localization`
* `reproduce-before-patch`
* `patch-acceptance-gate`
* `behavioral-diff-analysis`
* `agent-observability`
* `graphify-navigation`
* `cloud-run-deployment`
* `hero-demo-readiness`

## 9.3. Skill quality requirements

Mỗi skill phải có:

* YAML frontmatter hợp lệ.
* Name dạng lowercase-hyphen.
* Description tập trung vào **khi nào cần dùng**.
* Trigger rõ ràng.
* Scope.
* Preconditions.
* Required inputs.
* Ordered workflow.
* Evidence requirement.
* Completion criteria.
* Common failure modes.
* References dùng progressive disclosure.
* Scripts hoặc templates nếu cần.
* Version history.
* Test scenarios.

Không tạo skill chỉ để kể lại tài liệu dự án.

Quy tắc dự án cụ thể nên nằm ở Rules hoặc `AGENTS.md`, không biến tất cả thành Skill.

## 9.4. Skill verification

Với mỗi skill:

1. Tạo ít nhất hai pressure scenarios.
2. Ghi expected behavior.
3. Kiểm tra skill có trigger đúng.
4. Kiểm tra skill không trigger sai.
5. Kiểm tra agent tuân thủ stop condition.
6. Kiểm tra agent không bỏ qua verification.

Tạo:

`tests/foundation/skills-manifest.json`

và

`docs/runbooks/SKILLS-VALIDATION.md`

---

# 10. QODER CUSTOM AGENTS

Tạo project agents tại:

`.qoder/agents/<agent-name>.md`

Tạo tối thiểu:

## `team-lead.md`

* Điều phối toàn bộ.
* Không code trực tiếp khi có thể delegate.
* Kiểm soát scope.
* Gộp evidence.
* Quản lý quality gates.
* Không tự tuyên bố thành công.

## `research-architect.md`

* Read-only.
* Research architecture, SDK, repository và trade-off.
* Không sửa code.
* Phải phân biệt verified với inference.

## `repository-analyst.md`

* Dùng Graphify.
* Phân tích module, call chain, route và blast radius.
* Read-only.

## `product-modeler.md`

* Tạo persona, intent, journey và business invariant.
* Không patch code.

## `browser-explorer.md`

* Điều khiển browser.
* Không sửa source code.
* Chống prompt injection từ webpage.
* Thu evidence đầy đủ.

## `functional-judge.md`

* Dùng deterministic oracle trước model judgment.
* Không kết luận bug nếu thiếu evidence.

## `ux-judge.md`

* Đánh giá UX theo persona và goal.
* Phải ghi confidence.
* Không trộn subjective issue với functional bug.

## `reproduction-agent.md`

* Tạo minimal deterministic reproduction.
* Không sửa code.

## `fault-localizer.md`

* Dùng DOM, source map, network, trace, Graphify và AST.
* Trả top candidates.
* Không patch code.

## `patch-agent.md`

* Chỉ sửa vùng đã được phê duyệt.
* Patch nhỏ nhất.
* Không xóa test.
* Không refactor ngoài scope.

## `verification-agent.md`

* Độc lập với patch agent.
* Chạy build, tests và browser replay.
* Có quyền từ chối patch.

## `security-reviewer.md`

* Read-only hoặc limited command.
* Threat model và dependency review.
* Không sửa code nếu chưa được giao riêng.

## `devops-agent.md`

* Container, CI, Cloud Run, observability.
* Không được deploy production khi chưa phê duyệt.

## `memory-curator.md`

* Cập nhật project memory, decision log và failure learning.
* Không thay đổi architecture decision.

Với mỗi agent, khai báo:

* `name`
* `description`
* `tools`
* `skills`
* `mcpServers` nếu cần

Áp dụng least privilege.

Không để mọi agent có `Bash, Write, Edit` nếu không cần.

---

# 11. MCP CONFIGURATION

Tạo project-level `.mcp.json` hoặc dùng cơ chế project scope chính thức của Qoder.

Chỉ cấu hình server sau khi đã xác minh command.

Ưu tiên:

1. **Playwright MCP**

   * Browser automation và inspection.
2. **Graphify MCP**

   * Repository graph query.
3. **Context/documentation MCP**

   * Tra cứu documentation version hiện tại.
4. **GitHub MCP hoặc connector**

   * Chỉ nếu thực sự cần repository/PR workflow.
5. **Chrome DevTools MCP**

   * Chỉ khi cần network/performance/console sâu.

Không cài nhiều MCP có chức năng trùng nhau.

Mỗi MCP cần ghi:

* Purpose.
* Command.
* Scope.
* Permissions.
* Allowed agents.
* Secrets.
* Failure fallback.
* Verification command.

Không auto-allow toàn bộ MCP tool.

Áp dụng permission allowlist.

Tạo:

`docs/runbooks/MCP-SETUP.md`

và script kiểm tra:

`scripts/verify-foundation/check-mcp.*`

---

# 12. BOOTSTRAP SCRIPTS

Tạo script idempotent:

## `scripts/bootstrap/check-prerequisites.*`

Kiểm tra:

* Git.
* Docker.
* Node.
* pnpm.
* Python.
* uv.
* Qoder.
* Graphify.
* Browser dependencies.

## `scripts/bootstrap/install-tools.*`

Chỉ cài tool còn thiếu.

Không sửa global environment ngoài phạm vi cần thiết mà không báo.

## `scripts/bootstrap/setup-qoder.*`

* Validate `.qoder`.
* Reload skills nếu CLI hỗ trợ.
* Validate agents.
* Validate rules.
* Validate MCP.

## `scripts/bootstrap/setup-graphify.*`

* Install.
* Build.
* Query smoke test.
* Optional hook.

## `scripts/verify-foundation/verify-all.*`

Chạy:

* Markdown links.
* YAML frontmatter.
* JSON schema.
* Mermaid syntax nếu có checker.
* Qoder file layout.
* Skill manifest.
* Agent manifest.
* MCP config.
* Graphify output.
* Secret scan.
* Duplicate rule detection.
* Character budget của Qoder rules.
* Broken references.
* Git status.

Tạo `Makefile` hoặc task runner:

```text
make bootstrap
make graph
make graph-update
make validate-foundation
make docs-check
make skills-check
make agents-check
make mcp-check
```

Nếu môi trường Windows, cung cấp PowerShell equivalents.

---

# 13. PROMPT SYSTEM CHO QODER

Tạo thư mục:

`docs/prompts/`

Và các file:

## `00-QODER-FOUNDATION-BOOTSTRAP.md`

Prompt để Qoder đọc nền móng, kiểm tra project và xác nhận environment.

## `01-QODER-TEAM-LEAD-SYSTEM.md`

Prompt cho Team Lead:

* Đọc source of truth.
* Query Graphify.
* Lập plan.
* Delegate.
* Enforce quality gates.
* Không code ngoài scope.
* Không bỏ verification.

## `02-QODER-VERTICAL-SLICE.md`

Prompt triển khai vertical slice 14 ngày:

* One Next.js/React target app.
* One seeded bug.
* Browser action thật.
* Reproduction thật.
* File localization thật.
* Patch thật.
* Build thật.
* Browser retest thật.
* Before/after artifacts.

## `03-QODER-FAULT-LOCALIZER.md`

Prompt chuyên xây IP lõi:

* DOM → React component.
* React component → source file.
* Browser action → network request.
* Network request → API route.
* API route → service.
* Service → database.
* Source map.
* Stack trace.
* Graphify path.
* AST search.
* Git diff/blame.
* Candidate ranking.
* Confidence.
* Evidence.

## `04-QODER-PATCH-AND-VERIFY.md`

Prompt bắt buộc:

* Reproduce.
* Freeze evidence.
* Patch minimum.
* Build.
* Unit test.
* Integration test.
* Browser replay.
* Regression.
* Independent verifier.
* Reject if uncertain.

## `05-QODER-SECURITY-REVIEW.md`

Prompt kiểm tra:

* Sandbox.
* Prompt injection.
* Secret.
* Network egress.
* Dependency.
* Browser credentials.
* Unsafe command.
* Auto-merge boundary.

## `06-QODER-DEMO-READINESS.md`

Prompt chuẩn bị:

* Demo app.
* Seeded bug.
* Reset script.
* Clean starting state.
* Artifact capture.
* Presenter sequence.
* Backup video.
* Offline fallback.
* Timing.

## `07-QODER-30-DAY-EXPANSION.md`

Prompt cho giai đoạn evaluation và real-user validation.

## `08-QODER-90-DAY-PRODUCT.md`

Prompt cho benchmark, dataset, CI/CD và startup direction.

## `09-QODER-RECOVERY-PROMPT.md`

Prompt dùng khi Qoder:

* Lạc scope.
* Thay đổi kiến trúc.
* Test fail.
* Context quá lớn.
* Graph stale.
* Agent conflict.
* Tool unavailable.
* Patch loop không dừng.

Mỗi prompt phải độc lập, có:

* Role.
* Context.
* Inputs.
* Constraints.
* Required workflow.
* Output.
* Verification.
* Stop conditions.

---

# 14. ADAPTIVE COGNITIVE RUNTIME

Mặc dù sản phẩm chính là AutoQA, phải thiết kế một lớp “AI Amplifier” nội bộ.

Tạo:

`docs/architecture/ADAPTIVE-COGNITIVE-RUNTIME.md`

Lớp này quyết định:

* Task complexity.
* Model selection.
* Cheap-model-first.
* Escalation.
* Tool selection.
* Number of reasoning passes.
* Candidate generation.
* Critic.
* Verifier.
* Retry.
* Timeout.
* Cost budget.
* Confidence.
* Stop condition.
* Memory retrieval.
* Learning from prior failures.

Không gọi mọi model cho mọi bước.

Ví dụ:

* DOM parsing đơn giản → deterministic code hoặc model rẻ.
* Persona generation → fast model.
* Visual ambiguity → multimodal model.
* Root-cause reasoning → stronger model.
* Patch generation → coding model.
* Patch verification → independent model + deterministic tests.
* Final acceptance → rule-based gate, không chỉ model vote.

Tạo ADR giải thích vì sao runtime này là internal capability chứ không phải sản phẩm độc lập ở MVP.

---

# 15. FOUNDATION ACCEPTANCE GATE

Không được đánh dấu foundation hoàn tất nếu chưa đạt tất cả:

## Documentation

* Tất cả file bắt buộc tồn tại.
* Không có `TODO` hoặc `TBD` không có owner/deadline.
* Không có contradiction rõ ràng.
* Internal links hoạt động.
* ADR index đầy đủ.

## Qoder

* Rules đúng thư mục.
* Rules không vượt character budget.
* Skills có frontmatter hợp lệ.
* Skills được Qoder phát hiện.
* Agents có cấu hình hợp lệ.
* Agents có least-privilege tools.
* MCP được load hoặc ghi rõ unavailable.
* `AGENTS.md` được Qoder nhận diện.

## Graphify

* CLI chạy được.
* Graph được tạo.
* Graph query trả được path.
* Output không chứa secret.
* Freshness strategy tồn tại.
* Qoder có cách query graph.

## Engineering

* Bootstrap script chạy lại không phá hệ thống.
* Foundation verification pass.
* Không có secret trong Git.
* `.env.example` đầy đủ nhưng không chứa secret.
* Có rollback instructions.
* Có clean setup instructions.

## Architecture

* Core IP boundaries rõ.
* Dependency boundaries rõ.
* Sandbox/trust boundaries rõ.
* MVP không có unnecessary microservices.
* 14-day vertical slice khả thi.
* Có kill criteria.
* Có backup demo.

---

# 16. OUTPUT CUỐI CÙNG

Nếu có filesystem và terminal:

1. Tạo trực tiếp toàn bộ files.
2. Chạy bootstrap.
3. Cài Graphify.
4. Cấu hình Qoder.
5. Chạy validation.
6. Không chỉ in nội dung ra chat.
7. Không bắt đầu feature implementation sau khi foundation pass.
8. Dừng ở Foundation Completion Report.

Nếu không có filesystem:

1. Tạo một `FILE_MANIFEST.md`.
2. Xuất nội dung hoàn chỉnh của từng file.
3. Không dùng placeholder kiểu “add details here”.
4. Chia thành các phần theo thư mục.
5. Kèm script cài đặt.
6. Kèm checklist để Qoder tạo file tự động.

Tạo cuối cùng:

`FOUNDATION_COMPLETION_REPORT.md`

Báo cáo này phải có:

* Files created.
* Tools installed.
* Tool versions.
* Qoder rules created.
* Skills created.
* Agents created.
* MCP servers configured.
* Graphify status.
* Graph artifacts.
* Commands executed.
* Tests executed.
* Pass/fail.
* Known limitations.
* Decisions needing human review.
* Exact next prompt to run in Qoder Experts Mode.

---

# 17. CÁC ĐIỀU CẤM

* Không tự xây feature lớn trong nhiệm vụ foundation.
* Không tạo 30 file rỗng.
* Không tạo architecture chung chung.
* Không ghi technology buzzwords nếu không có vai trò.
* Không bê nguyên OpenHands vào cùng process nếu SDK/service boundary tốt hơn.
* Không dùng ba browser frameworks làm ba lõi song song.
* Không dùng Skyvern trong MVP nếu chưa có ADR.
* Không cho model judge là oracle duy nhất.
* Không patch trước reproduction.
* Không merge trước independent verification.
* Không bỏ qua license/security audit.
* Không cài skill lạ mà chưa đọc nội dung.
* Không chạy script tải từ Internet mà chưa kiểm tra.
* Không cài MCP server không cần thiết.
* Không cho mọi agent quyền Bash/Edit/Write.
* Không commit secret.
* Không hardcode API key.
* Không tuyên bố pass nếu command fail.
* Không sửa report nghiên cứu để làm đẹp kết quả.
* Không che giấu uncertainty.
* Không hỏi lại những gì đã có trong báo cáo.
* Nếu thiếu chi tiết nhỏ, đưa ra assumption có đánh dấu và tiếp tục.
* Nếu có quyết định kiến trúc lớn chưa chắc chắn, tạo ADR với trạng thái Proposed và recommendation rõ ràng.

---

# 18. THỨ TỰ THỰC THI

Thực hiện đúng thứ tự:

1. Audit report và environment.
2. Kiểm tra repository.
3. Xác minh tool/API quan trọng.
4. Tạo Project Brief và PRD.
5. Đề xuất 2–3 architecture approaches.
6. Chọn architecture và tạo ADR.
7. Tạo toàn bộ architecture documents.
8. Tạo roadmap 14/30/90.
9. Tạo source-of-truth và project memory.
10. Tạo `AGENTS.md` và `CLAUDE.md`.
11. Tạo Qoder Rules.
12. Tạo Qoder Skills.
13. Tạo Qoder Custom Agents.
14. Cấu hình MCP.
15. Cài và chạy Graphify.
16. Tạo bootstrap scripts.
17. Tạo Qoder execution prompts.
18. Chạy foundation validation.
19. Sửa mọi lỗi foundation.
20. Xuất Foundation Completion Report.
21. Dừng lại và chờ giai đoạn implementation.

Bắt đầu ngay từ Phase 0.

Không mở đầu dài dòng.

Không chỉ giải thích kế hoạch.

Hãy thực hiện và tạo artifacts thật.
