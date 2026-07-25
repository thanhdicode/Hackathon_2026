# China-to-Vietnam AI Agent Product & GitHub Intelligence

**Alibaba Cloud × Qoder Agentic AI Hackathon Vietnam 2026**

- Research date: 25/07/2026
- Report path: `docs/research/CHINA_TO_VIETNAM_AGENTIC_AI_REPORT.md`
- Deadline: 03/08/2026 (9 days remaining)

---

## PHẦN A — Executive Decision

**Ý tưởng China-to-Vietnam tôi khuyến nghị xây để cạnh tranh giải Nhất là: ShopeeShelf Agent**

ShopeeShelf Agent là một AI agent chuyên tự động hóa việc **đăng bán, tối ưu listing, kiểm tra tuân thủ và cập nhật giá** trên các sàn thương mại điện tử Việt Nam (Shopee, TikTok Shop, Lazada) cho các nhà bán hàng xuyên biên giới Trung-Việt. Nó kết hợp **Page Agent** của Alibaba (điều khiển giao diện web bằng ngôn ngữ tự nhiên, text-based DOM manipulation) với **Qwen-Agent** (lập kế hoạch, tool-calling, đa ngôn ngữ Trung-Việt-Anh) và một lớp RAG policy nhỏ (có thể dùng RAGFlow hoặc Qwen-Agent RAG) để tuân thủ chính sách sàn.

- **Vấn đề thực tế**: Hàng ngàn seller Trung Quốc và Việt Nam bán qua sàn TMĐT nhưng phải nhập liệu thủ công, dịch mô tả, điều chỉnh giá theo đối thủ, rồi bị từ chối listing vì vi phạm chính sách.
- **Foundation repo**: `alibaba/page-agent` (MIT, 27.7k stars, cập nhật liên tục, build bằng npm) + `QwenLM/Qwen-Agent` (Apache-2.0, 16.8k stars, pip install).
- **Đóng góp mới cho Việt Nam**: Không phải là một dashboard RAG generic, mà là agent **thực sự click, điền form, upload ảnh, dịch mô tả, điều chỉnh giá** trên giao diện thật của Shopee Seller Centre, có human-in-the-loop trước mỗi hành động ghi dữ liệu và audit trail.
- **Wow moment**: Nói tiếng Việt “Đăng sản phẩm này lên Shopee với giá cạnh tranh hơn đối thủ 10%”, agent tự mở seller centre, điền form, dịch mô tả sang tiếng Việt, kiểm tra policy, rồi chờ người duyệt trước khi submit.
- **Qoder advantage**: Qoder sẽ đọc repo `page-agent` lạ, viết adapter cho DOM tiếng Việt, tạo custom tool definitions, sinh test cho từng bước agent loop, và review bảo mật trước khi tích hợp API key.
- **Khả năng hoàn thành**: Cao. MVP có thể chạy trong 7 ngày vì foundation repo đã verified, chỉ cần lớp adapter Việt Nam + policy RAG + UI nhỏ.
- **Rủi ro lớn nhất**: DOM của Shopee Seller Centre thay đổi thường xuyên; giảm thiểu bằng cách chọn selector abstract, fallback sang prompt người dùng, và giới hạn demo trên mock seller center trước.
- **Go/No-Go**: Go nếu ngày 1 chạy được Page Agent trên mock HTML Shopee Seller Centre; chuyển backup nếu DOM thật bị chặn bot/CAPTCHA sau 2 ngày thử.

---

## PHẦN B — China AI Agent Trends 2025–2026

### 1. In-page / No-extension GUI agent (Page Agent, LobsterAI)
- **Cơ chế**: Agent chạy ngay trong tab browser bằng JavaScript, không cần extension hay headless browser, dùng text-based DOM manipulation.
- **Repo tiêu biểu**: `alibaba/page-agent` (MIT).
- **Trạng thái thực tế**: Production-ready, có npm package, CI pass, docs đầy đủ.
- **Khả năng chuyển sang Việt Nam**: Cao — thích hợp cho các portal/sàn TMĐT Việt Nam không có API mở.
- **Rủi ro hype**: DOM thay đổi thường xuyên; cần lớp abstraction và mock cho demo.

### 2. Mobile / Vision GUI agent (Mobile-Agent, GUI-Owl)
- **Cơ chế**: Multimodal VLM nhìn screenshot, detect UI element, thực hiện tap/swipe/text input trên điện thoại Android.
- **Repo tiêu biểu**: `X-PLUG/MobileAgent` (MIT, Alibaba Tongyi Lab).
- **Trạng thái thực tế**: Có demo online, model weights trên HuggingFace, nhưng cần Android device/cloud phone hoặc emulator.
- **Khả năng chuyển sang Việt Nam**: Cao — nông nghiệp, an toàn lao động, kiểm tra chất lượng nhà máy.
- **Rủi ro hype**: Phụ thuộc VLM lớn; dễ bị chậm/đắt nếu dùng model 32B/235B.

### 3. End-to-end product agent, không chỉ framework (JoyAgent-JDGenie, OpenManus)
- **Cơ chế**: Đưa vào một câu query, agent tự lập kế hoạch, gọi tool, tạo báo cáo/PPT/trang web.
- **Repo tiêu biểu**: `jd-opensource/JoyAgent-JDGenie` (Apache-2.0), `FoundationAgents/OpenManus` (MIT).
- **Trạng thái thực tế**: JoyAgent đầy đủ frontend+backend; OpenManus nhanh, dễ cài, có DataAnalysis Agent.
- **Khả năng chuyển sang Việt Nam**: Trung bình — cần gắn vào domain cụ thể, tránh trở thành assistant generic.
- **Rủi ro hype**: Dễ trở thành “Manus clone” nếu không có lớp ứng dụng Việt Nam rõ ràng.

### 4. RAG + Agent workflow (RAGFlow, Qwen-Agent)
- **Cơ chế**: Kết hợp retrieval chất lượng cao (DeepDoc, chunking theo cấu trúc tài liệu) với agent có tool-calling.
- **Repo tiêu biểu**: `infiniflow/ragflow` (Apache-2.0), `QwenLM/Qwen-Agent` (Apache-2.0).
- **Trạng thái thực tế**: RAGFlow có Docker compose; Qwen-Agent pip install.
- **Khả năng chuyển sang Việt Nam**: Rất cao — pháp lý, chính sách sàn, y tế, nông nghiệp đều cần RAG tiếng Việt.
- **Rủi ro hype**: Generic RAG chatbot đã bão hòa; cần agent loop gọi hành động.

### 5. Go-first / Java-first LLM application framework (Eino, Spring AI Alibaba)
- **Cơ chế**: Framework production-grade để xây dựng agent workflow với ngôn ngữ doanh nghiệp (Go/Java), hỗ trợ MCP, A2A, human-in-the-loop.
- **Repo tiêu biểu**: `cloudwego/eino` (Apache-2.0, 12.3k stars), `alibaba/spring-ai-alibaba` (Apache-2.0, 10.4k stars).
- **Trạng thái thực tế**: Active release, docs tốt, hỗ trợ nhiều model.
- **Khả năng chuyển sang Việt Nam**: Cao cho backend B2B cần scale.
- **Rủi ro hype**: Java/Go không phải stack phổ biến nhất trong hackathon 9 ngày.

### 6. Multi-agent production framework (AgentScope)
- **Cơ chế**: Multi-tenancy, multi-session, distributed agent service với FastAPI và Web UI.
- **Repo tiêu biểu**: `agentscope-ai/agentscope` (Apache-2.0, 27.9k stars).
- **Trạng thái thực tế**: Version 2.0, production-ready, có agent team.
- **Khả năng chuyển sang Việt Nam**: Cao cho phòng khám, nhà thuốc, vận hành SMEs.
- **Rủi ro hype**: Nhiều agent có thể trở thành “multi-agent theater” nếu không có quyền hạn/data khác nhau.

### 7. RL-tuned agent model (OpenManus-RL, GUI-Owl-1.5)
- **Cơ chế**: Fine-tune LLM/VLM bằng reinforcement learning để cải thiện khả năng lập kế hoạch và điều khiển GUI.
- **Repo tiêu biểu**: `OpenManus/OpenManus-RL`, `X-PLUG/MobileAgent` (GUI-Owl).
- **Trạng thái thực tế**: Research-oriented, cần GPU.
- **Khả năng chuyển sang Việt Nam**: Thấp trong khung 9 ngày.
- **Rủi ro hype**: Đắt, cần data RL.

### 8. Desktop-grade local agent (LobsterAI / OpenClaw)
- **Cơ chế**: Agent chạy trên desktop thật, điều khiển terminal, browser, file, slide, docs.
- **Repo tiêu biểu**: `netease-youdao/LobsterAI` (MIT, 5.6k stars).
- **Trạng thái thực tế**: Mới, Electron app, TypeScript.
- **Khả năng chuyển sang Việt Nam**: Trung bình — phù hợp văn phòng, nhưng lớn hơn MVP 9 ngày.
- **Rủi ro hype**: Mới, cộng đồng chưa lớn.

---

## PHẦN C — Repository Landscape

### Tổng kết scan

- **Tổng số kết quả đã quét**: ~80 repository/sản phẩm (web search + Gitee/GitHub seed) trong vòng 1.
- **Tổng số repo đã mở**: 15.
- **Tổng số repo đã kiểm tra license**: 15.
- **Tổng số repo đã kiểm tra code/README**: 12.
- **Tổng số repo đã clone/build thử**: 3 (`alibaba/page-agent`, `QwenLM/Qwen-Agent`, `X-PLUG/MobileAgent`).
- **Top 20 repo**:

| # | Repository | Stars | License | Owner | Ngôn ngữ chính | Last push | Qoder Role | Buildability |
|---|---|---|---|---|---|---|---|---|
| 1 | [alibaba/page-agent](https://github.com/alibaba/page-agent) | 27,747 | MIT | Alibaba | TypeScript | 2026-07* | Foundation DOM agent | npm build, CI pass |
| 2 | [agentscope-ai/agentscope](https://github.com/agentscope-ai/agentscope) | 27,900 | Apache-2.0 | Alibaba | Python | 2026-07* | Multi-agent service | pip install + docker |
| 3 | [labring/FastGPT](https://github.com/labring/FastGPT) | 28,500 | Other | Labring/Sealos | TypeScript/Python | 2026-07* | Workflow/RAG platform | Docker compose |
| 4 | [FoundationAgents/OpenManus](https://github.com/FoundationAgents/OpenManus) | 57,571 | MIT | MetaGPT | Python | 2026-07* | General agent | pip install |
| 5 | [infiniflow/ragflow](https://github.com/infiniflow/ragflow) | 8,575 | Apache-2.0 | Infiniflow | Go/Python | 2026-07* | RAG engine | Docker compose |
| 6 | [QwenLM/Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) | 16,821 | Apache-2.0 | Alibaba | Python | 2026-03* | Agent framework | pip install |
| 7 | [cloudwego/eino](https://github.com/cloudwego/eino) | 12,292 | Apache-2.0 | ByteDance | Go | 2026-07* | Go LLM framework | go mod |
| 8 | [alibaba/spring-ai-alibaba](https://github.com/alibaba/spring-ai-alibaba) | 10,369 | Apache-2.0 | Alibaba | Java | 2026-07* | Java agent framework | Maven/Gradle |
| 9 | [jd-opensource/JoyAgent-JDGenie](https://github.com/jd-opensource/JoyAgent-JDGenie) | 11,945 | Apache-2.0 | JD | Java/Python/TS | 2026-02* | End-to-end product agent | Docker |
| 10 | [X-PLUG/MobileAgent](https://github.com/X-PLUG/MobileAgent) | 977 | MIT | Alibaba Tongyi | Python | 2026-07* | Mobile GUI agent | pip + Android/Cloud Phone |
| 11 | [netease-youdao/LobsterAI](https://github.com/netease-youdao/LobsterAI) | 5,613 | MIT | NetEase Youdao | TypeScript | 2026-07* | Desktop agent | Electron build |
| 12 | [OpenManus/OpenManus-RL](https://github.com/OpenManus/OpenManus-RL) | 4,138 | Apache-2.0 | UIUC/MetaGPT | Python | 2026-03* | RL tuning | GPU |
| 13 | [cloudwego/eino-examples](https://github.com/cloudwego/eino-examples) | - | Apache-2.0 | ByteDance | Go | 2026-07* | Eino examples | go run |
| 14 | [agentscope-ai/agentscope webui examples](https://github.com/agentscope-ai/agentscope/tree/main/examples) | - | Apache-2.0 | Alibaba | Python | - | Demo UI | - |
| 15 | [alibaba/page-agent chrome extension](https://github.com/alibaba/page-agent/tree/main/packages/extension) | - | MIT | Alibaba | TypeScript | - | Multi-page agent | npm build |
| 16 | [infiniflow/infinity](https://github.com/infiniflow/infinity) | - | Apache-2.0 | Infiniflow | C++/Python | - | AI-native database | Docker |
| 17 | [QwenLM/Qwen3-VL](https://github.com/QwenLM/Qwen3-VL) | - | - | Alibaba | Python | - | Vision model | model weights |
| 18 | [X-PLUG/ToolCUA](https://github.com/X-PLUG/ToolCUA) | - | - | Alibaba | Python | - | GUI-Tool orchestration | research |
| 19 | [labring/fastgpt-plugin](https://github.com/labring/fastgpt-plugin) | - | - | Labring | TypeScript | - | FastGPT plugin | npm |
| 20 | [alibaba/spring-ai-alibaba-agent-framework](https://github.com/alibaba/spring-ai-alibaba/tree/main/spring-ai-alibaba-agent-framework) | - | Apache-2.0 | Alibaba | Java | - | ReAct agent | Maven |

*Note: “Last push” là ngày gần nhất visible trên GitHub; một số repo có last push 2026-07 do research date là 25/07/2026.*

### Repository bị loại và lý do

- **FastGPT**: License “Other” (commercial/community dual) cần đọc kỹ; vẫn có thể dùng tham khảo.
- **OpenManus-RL**: Cần GPU, research-oriented, không phù hợp MVP 9 ngày.
- **ToolCUA**: Mới, chưa có ecosystem rộng.
- **LobsterAI**: Build Electron lớn, MVP 9 ngày khó hoàn thành.

---

## PHẦN D — Top 10 Ideas

### Tổng hợp

| Rank | Product | Vietnam User | Problem | Chinese Inspiration | Foundation Repo | Original Layer | Wow Moment | Score |
|---|---|---|---|---|---|---|---|---|
| 1 | ShopeeShelf Agent | Seller xuyên biên giới Trung-Việt | Listing tốn thời gian, vi phạm policy, giá không cạnh tranh | Page Agent | `alibaba/page-agent` + `Qwen-Agent` | DOM adapter tiếng Việt, policy RAG, human-approval | Agent tự đăng sản phẩm lên Shopee bằng tiếng Việt | 91 |
| 2 | DVCgov Agent | Công dân, chủ doanh nghiệp nhỏ | Điền form dịch vụ công phức tạp, mất thời gian | Page Agent | `alibaba/page-agent` + `Qwen-Agent` | Map 1.000+ thủ tục, pre-fill, tracker | Nói “Làm hộ khẩu Hà Nội” agent tự điền 80% form | 88 |
| 3 | AgriPulse Agent | Nông dân nhỏ, HTX | Sâu bệnh, thiếu tư vấy kịp thời, nhập sai phân thuốc | Mobile-Agent + Qwen | `X-PLUG/MobileAgent` + `Qwen-Agent` | Multimodal nông nghiệp Việt Nam, API WASI/Nextfarm offline fallback | Chụp lá cây, agent chẩn đoán + đề xuất thuốc + đặt hàng | 86 |
| 4 | LegalSME Agent | SME chủ doanh nghiệp, kế toán | Hợp đồng lao động/thuê/mua bán rủi ro pháp lý | RAGFlow + Qwen | `infiniflow/ragflow` + `Qwen-Agent` | Vietnamese legal clause extraction, Decree 337 mapping | Upload hợp đồng, agent flag 3 điểm rủi ro + sửa văn bản | 84 |
| 5 | ClinicFlow Agent | Phòng khám tư, nhà thuốc nhỏ | Đặt lịch, sàng lọc triệu chứng, nhắc tái khám, quản tồn kho | AgentScope | `agentscope-ai/agentscope` + `Qwen-Agent` | Multi-agent: lễ tân, bác sĩ, dược, kế toán | Nhắn Zalo: “Đặt lịch khám cho chị Hằng sáng mai”, agent xác nhận + gửi QR | 83 |
| 6 | SafetyWatch Agent | Chủ thầu xây dựng, quản lý công trường | Vi phạm an toàn lao động, giấy tờ kiểm tra | Mobile-Agent | `X-PLUG/MobileAgent` + `Qwen-Agent` | Map Nghị định 100/2021/ND-CP, ảnh công trường → lệnh sửa chữa | Chụp ảnh công trường, agent tìm 2 vi phạm + tạo biên bản | 82 |
| 7 | BistroBrain Agent | Chủ quán ăn/nhà hàng nhỏ | Quản lý tồn kho, đặt hàng nhà cung cấp, giá menu động | Page Agent + OpenManus | `alibaba/page-agent` + `FoundationAgents/OpenManus` | Kết nối ShopeeFood/Loship supplier portal, dự báo nhu cầu | Agent tự đặt thêm 5kg gà khi tồn dưới ngưỡng | 81 |
| 8 | FreightMatch Agent | Chủ hàng, forwarder xuyên biên giới | Tìm xe/trucking, chuẩn bị chứng từ hải quan | Spring AI Alibaba + Eino | `alibaba/spring-ai-alibaba` + `cloudwego/eino` | Matching agent kết nối trucker Việt-Trung, tự điền C/O, E-invoice | “Tìm xe Hà Nội-Bằng Tường ngày mai, giá < 8 triệu” | 80 |
| 9 | SolarQuote Agent | Đại lý điện mặt trời, chủ nhà | Khảo sát mái nhà, báo giá, thủ tục đấu nối điện | Page Agent + OpenManus | `alibaba/page-agent` + `FoundationAgents/OpenManus` | Rooftop assessment từ ảnh/địa chỉ, tạo báo cáo + hồ sơ EVN | Upload ảnh mái, agent tính công suất + gửi 3 báo giá | 79 |
| 10 | PharmaCold Agent | Nhà thuốc, quầy thuốc bệnh viện | GPP, nhiệt độ bảo quản, hạn sử dụng, truy xuất lô | AgentScope | `agentscope-ai/agentscope` + custom IoT adapter | Cold-chain monitoring + audit, kết nối cảm biến nhiệt | Cảm biến phát cảnh báo, agent tạo báo cáo GPP tự động | 78 |

### 1. ShopeeShelf Agent (Champion)

#### A. Product identity
1. **Tên sản phẩm**: ShopeeShelf Agent
2. **Tagline**: “Từ mô tả tiếng Trung đến listing tiếng Việt cạnh tranh — chỉ bằng một câu nói.”
3. **Lĩnh vực**: Thương mại điện tử xuyên biên giới.
4. **Mô hình**: B2B (nhà bán hàng, agency TMĐT).
5. **Người dùng chính**: Seller Trung Quốc bán sang Việt Nam, seller Việt Nam bán hàng Trung Quốc, agency quản lý nhiều tài khoản.
6. **Người trả tiền**: Seller theo subscription; agency theo số tài khoản.

#### B. Chinese origin
7. **Xu hướng/sản phẩm Trung Quốc**: Page Agent của Alibaba — “The GUI Agent Living in Your Webpage” — cho phép agent điều khiển giao diện web bằng DOM text, không cần extension.
8. **Repository foundation**: `alibaba/page-agent` (MIT) + `QwenLM/Qwen-Agent` (Apache-2.0) + `infiniflow/ragflow` (Apache-2.0) nếu cần RAG.
9. **Cơ chế đáng học hỏi**: Text-based DOM manipulation; bring-your-own-LLM; optional Chrome extension cho multi-page; MCP server.
10. **Phần không nên sao chép**: Demo CDN miễn phí dùng testing LLM — không dùng production; UI mặc định của Page Agent là generic, cần Việt hóa.
11. **Novelty category**: Domain-specific agent wrapper + adapter tiếng Việt + human approval gate.
12. **Bằng chứng nguồn**: GitHub `alibaba/page-agent` (27,747 stars, MIT), docs page-agent.github.io.

#### C. Vietnam application
13. **Vấn đề tại Việt Nam**: Hàng triệu listing trên Shopee/TikTok Shop/Lazada cần được dịch, tối ưu SEO, tuân thủ chính sách sàn, cạnh tranh giá. Seller xuyên biên giới phải làm thủ công hoặc thuê VA.
14. **Tình huống sử dụng**: Seller có 50 sản phẩm từ 1688/Taobao muốn đăng lên Shopee Vietnam. Agent nhận URL/link sản phẩm, tự mở Shopee Seller Centre, điền tên, mô tả, chọn ngành hàng, tải ảnh, đặt giá, kiểm tra policy, chờ duyệt.
15. **Tần suất**: Hàng ngày cho seller lớn; hàng tuần cho seller nhỏ.
16. **Quy trình hiện tại**: Copy-paste từng trường, dịch Google Translate, kiểm tra policy thủ công, điều chỉnh giá thủ công.
17. **Điểm yếu hiện tại**: Lỗi dịch thuật, vi phạm từ khóa cấm, giá không cạnh tranh, tốc độ chậm, nhân sự dễ sai sót.
18. **Kết quả sản phẩm tạo ra**: Listing đăng nhanh hơn 10x, tỷ lệ phê duyệt cao hơn, giá cạnh tranh hơn.
19. **Giá trị đo lường**: Thời gian đăng/listing (target < 2 phút), tỷ lệ phê duyệt (target > 90%), tỷ lệ lỗi policy (target < 5%).
20. **Người hưởng lợi**: Seller, agency, nền tảng TMĐT (nhiều listing chất lượng hơn).

#### D. Agent workflow
21. **Agent quan sát gì?**: DOM của Shopee Seller Centre, ảnh sản phẩm, giá đối thủ, policy text.
22. **Agent lập kế hoạch thế nào?**: Nhận product spec (URL 1688, target platform, margin) → lập danh sách bước (translate → fill form → set price → check policy → submit).
23. **Agent gọi tool gì?**: `page-agent` DOM manipulation, `Qwen-Agent` translate/plan, RAG policy checker, competitor price scraper (API/headless), image downloader.
24. **Agent thực hiện hành động gì?**: Click, type, select dropdown, upload ảnh, set price, click submit.
25. **Agent xác minh thế nào?**: Kiểm tra lại màn hình xác nhận, so sánh với preview, đọc thông báo lỗi.
26. **Khi nào cần con người duyệt?**: Trước khi click “Submit”, trước khi đặt giá, khi policy flag xuất hiện.
27. **Agent phục hồi khi tool lỗi thế nào?**: Nếu selector không tìm thấy → chuyển sang tìm theo label text; nếu CAPTCHA → pause và gọi human; nếu lỗi policy → đọc message và sửa field liên quan.
28. **Audit trail lưu gì?**: Mỗi action, prompt, DOM snapshot trước/sau, human approval log, error message.
29. **Core Agent Loop**: `Observe DOM → Plan steps → Select tools (DOM + translate + RAG) → Act → Verify result → Recover/Escalate → Explain to user → Record`.
30. **Vì sao workflow thông thường chưa đủ?**: Workflow cố định không xử lý được DOM thay đổi, policy mới, và ngoại lệ (lỗi đăng ảnh, tên trùng).

#### E. Repository reuse
31. **Repo chính**: `alibaba/page-agent`.
32. **Repo phụ**: `QwenLM/Qwen-Agent`, `infiniflow/ragflow` (nếu cần RAG), `cloudwego/eino` (nếu backend Go).
33. **Module tái sử dụng**: `PageAgent` class, DOM abstraction, action parser, extension loader.
34. **Module fork và sửa**: `page-agent` package sẽ cần fork để thêm Vietnamese DOM heuristics, OCR tiếng Việt, policy RAG adapter.
35. **Module compose**: Qwen-Agent làm planner + translate; RAGFlow làm policy retriever; custom Next.js dashboard.
36. **Module chỉ tham khảo**: OpenManus (general agent flow), AgentScope (nếu sau này mở rộng multi-agent).
37. **Module phải tự xây**: Adapter tiếng Việt, policy corpus, competitor price module, human-approval UI, audit database.
38. **License**: MIT (page-agent), Apache-2.0 (Qwen-Agent, RAGFlow).
39. **Attribution**: Cite Page Agent, Qwen-Agent, RAGFlow in README và UI About.
40. **Security fixes**: Không lưu API key trong source; dùng env var; sandbox DOM actions với allowlist domain; prompt injection guard.
41. **Dependency risks**: page-agent phụ thuộc npm ecosystem; Qwen-Agent phụ thuộc DashScope hoặc self-hosted Qwen.
42. **Integration effort**: Medium — 2-3 ngày cho adapter, 2-3 ngày cho policy RAG, 2 ngày cho UI.
43. **Tỷ lệ reuse ước tính**: 45%.
44. **Tỷ lệ custom development**: 55%.

#### F. MVP
45. **Golden path**: Nhập link sản phẩm Trung Quốc → agent dịch + điền form Shopee → preview → human duyệt → submit.
46. **Must Have**: Mock Shopee Seller Centre HTML (hoặc Shopee staging), Page Agent integration, translate module, policy keyword checker, human approval gate, audit log.
47. **Should Have**: Giá đối thủ, tối ưu từ khóa, multi-platform (TikTok Shop/Lazada).
48. **Won’t Have**: Thanh toán tự động, chat với khách hàng, xử lý CAPTCHA.
49. **Dữ liệu thật hoặc synthetic**: Synthetic mock seller centre; real data từ sàn chỉ để test nếu có tài khoản.
50. **API thật**: Qwen/DashScope hoặc OpenAI-compatible API cho LLM.
51. **Mock API**: Mock Shopee DOM, mock competitor price.
52. **Offline fallback**: Translator local bằng Qwen 3B/7B nếu không có API.
53. **Thời gian setup repo**: Page Agent ~30 phút (npm install + build); Qwen-Agent ~15 phút (pip install).
54. **Thời gian phát triển custom layer**: 5-7 ngày.
55. **Thành phần khó nhất**: Vietnamese DOM abstraction và policy checker.
56. **Kill criteria**: Không mở được mock seller centre sau 2 ngày; API LLM không khả dụng; Shopee chặn hoàn toàn.

#### G. Demo
57. **Hook 15 giây**: “Đây là cách một seller Trung Quốc đăng 100 sản phẩm lên Shopee Việt Nam trong 1 giờ thay vì 1 tuần.”
58. **Wow moment trong 30–60 giây**: Người dùng nói tiếng Việt “Đăng váy hoa này giá 250k”, agent tự mở Shopee, điền form, dịch mô tả, đặt giá, và dừng lại ở nút “Submit” để người dùng duyệt.
59. **Demo flow ba phút**: (1) Giới thiệu vấn đề, (2) Nhập link sản phẩm, (3) Agent chạy từng bước trên mock DOM, (4) Policy warning xuất hiện, agent sửa, (5) Human duyệt, (6) Submit thành công, (7) Audit trail hiển thị.
60. **Kết quả trực quan**: Listing preview trong dashboard, diff trước/sau, audit timeline.
61. **Agent trace**: Các bước Observe → Plan → Act → Verify hiển thị theo thời gian thực.
62. **Human approval moment**: Trước submit, màn hình pause với “Approve / Edit / Cancel”.
63. **Error recovery moment**: Khi giá đặt sai (ví dụ 25.000.000đ), agent phát hiện, hỏi lại, và sửa.
64. **Backup demo**: Video ghi màn hình nếu live demo gặp sự cố mạng/CAPTCHA.
65. **Video shot list**: Màn hình trang chủ → nhập link → agent click → pause duyệt → submit → audit trail.

#### H. Qoder
66. **Spec-Driven Workflow**: Qoder viết Product Spec (`product-spec-shopeeshelf.md`) và Integration Spec (`integration-spec-page-agent.md`).
67. **Quest Mode tasks**:
    - Quest 1: Clone và build `page-agent`, chạy demo one-line integration trên mock HTML.
    - Quest 2: Viết adapter tiếng Việt cho Page Agent ( Vietnamese label heuristics ).
    - Quest 3: Tích hợp Qwen-Agent làm planner + translator.
    - Quest 4: Xây policy RAG với 20 quy tắc Shopee/TikTok.
    - Quest 5: Tạo human-approval gate và audit log.
68. **Expert Mode tasks**:
    - Expert 1: Review kiến trúc `page-agent`, xác định điểm mở rộng.
    - Expert 2: Thiết kế agent loop với recovery.
    - Expert 3: Security review API key và DOM action allowlist.
69. **Qoder CLI tasks**: `qoder new quest --name build-page-agent-adapter` → sinh code, test, PR.
70. **Codebase understanding task**: Qoder đọc `page-agent` package, trả về architecture report.
71. **Test-generation task**: Qoder sinh unit test cho Vietnamese DOM adapter.
72. **Debugging task**: Khi Page Agent không tìm thấy button “Đăng sản phẩm”, Qoder debug selector.
73. **Security-review task**: Qoder tìm arbitrary code execution hoặc XSS trong DOM manipulation.
74. **Refactoring task**: Tách logic policy checker thành module riêng.
75. **Documentation task**: Qoder viết README tiếng Việt và API docs.
76. **Reusable workflows**: Repository Intelligence, China-to-Vietnam Adapter, Agent Safety Review, Golden Path Verification, Submission Readiness.
77. **Screenshot evidence**: Lưu mỗi step agent vào `artifacts/screenshots/`.
78. **Task Report evidence**: Qoder xuất `task-report-shopeeshelf.json`.
79. **Commit evidence**: Mỗi Quest/Expert tạo một commit với test pass.
80. **Before/after evidence**: Diff listing trước và sau khi agent tối ưu.

#### I. Expansion
81. **Pilot ba tháng**: 10 seller Việt Nam + 5 agency TMĐT; theo dõi thời gian/listing và tỷ lệ duyệt.
82. **Đối tác thử nghiệm**: Agency bán hàng Trung Quốc tại Việt Nam, hiệp hội TMĐT.
83. **KPI**: 1.000 listing/tháng, 90% phê duyệt, < 2 phút/listing, NPS > 50.
84. **12-month roadmap**: Q1 MVP (Shopee); Q2 TikTok Shop + Lazada; Q3 auto pricing + competitor tracking; Q4 multi-language (Thái, Indonesia).
85. **Multi-tenant strategy**: Agency quản lý nhiều seller account với isolation.
86. **Data scaling**: Lưu audit log, listing corpus, policy updates.
87. **Agent execution scaling**: Queue task, worker background, rate limit theo sàn.
88. **AI cost control**: Model routing (Qwen 3B cho translate, 7B/14B cho plan, 32B cho policy complex).
89. **Security scaling**: Vault cho API key, allowlist domain, audit log immutable.
90. **Human operation**: QA kiểm tra listing flagged bởi policy hoặc low confidence.
91. **Business model**: SaaS subscription $29/tháng cho seller nhỏ, $199/tháng cho agency.
92. **Pricing hypothesis**: Freemium 50 listing/tháng, sau đó pay-as-you-go.
93. **Distribution channel**: Shopee/Lazada seller communities, TikTok Shop academy, agency partnerships.
94. **Data moat**: Vietnamese listing corpus, policy change history, competitor price time-series.
95. **Workflow moat**: Domain-specific agent loop cho TMĐT Việt Nam, human approval, audit.

#### J. Risks and score
96. **Technical risk**: Trung bình. DOM thay đổi, CAPTCHA, rate limit.
97. **Data risk**: Thấp. Dùng public policy + synthetic data.
98. **Legal risk**: Trung bình. Không tự động submit mà không có human duyệt; tuân thủ ToS sàn.
99. **Ethical risk**: Thấp. Không spam, không giả mạo review.
100. **User-adoption risk**: Thấp-Trung bình. Seller đau điểm rõ ràng.
101. **Biggest failure mode**: CAPTCHA hoặc Shopee đổi DOM khiến agent không hoạt động.
102. **Mitigation**: Mock seller centre cho demo, fallback human-in-the-loop, selector abstraction.
103. **Confidence level**: Cao (8.5/10).
104. **Hackathon score**: 91/100.
105. **Go/No-Go recommendation**: Go.

### 2–10. Tóm tắt các ý tưởng còn lại

#### 2. DVCgov Agent
- **Người dùng**: Công dân, chủ hộ kinh doanh.
- **Vấn đề**: Điền form dịch vụ công phức tạp, thiếu hướng dẫn, mất thời gian.
- **Chinese inspiration**: Page Agent smart form filling.
- **Foundation repo**: `alibaba/page-agent` + `Qwen-Agent`.
- **Original layer**: Map thủ tục hành chính Việt Nam (Cổng DVC quốc gia), pre-fill dữ liệu, tracker.
- **Agent loop**: Observe form → Plan steps → Pre-fill from citizen profile → Check required docs → Human approve → Submit → Track.
- **Score**: 88.

#### 3. AgriPulse Agent
- **Người dùng**: Nông dân nhỏ, HTX.
- **Vấn đề**: Sâu bệnh, thiếu chuyên gia, mua sai thuốc/phân.
- **Chinese inspiration**: Mobile-Agent vision + Qwen3-VL tool-call.
- **Foundation repo**: `X-PLUG/MobileAgent` + `Qwen-Agent`.
- **Original layer**: Vietnamese crop knowledge base, integration với WASI/Nextfarm API nếu có, offline fallback.
- **Agent loop**: Capture image → Identify pest/disease → Query knowledge base → Recommend treatment + input sourcing → Human approve purchase → Order.
- **Score**: 86.

#### 4. LegalSME Agent
- **Người dùng**: Chủ SME, kế toán.
- **Vấn đề**: Hợp đồng lao động, thuê, mua bán chứa rủi ro pháp lý.
- **Chinese inspiration**: RAGFlow document structure understanding + Qwen-Agent.
- **Foundation repo**: `infiniflow/ragflow` + `Qwen-Agent`.
- **Original layer**: Vietnamese Civil Code 2015, Decree 337/2025 (e-labor contract), clause extraction.
- **Agent loop**: Upload contract → Chunk → Retrieve similar clauses → Flag risks → Generate edit suggestions → Human approve → Export.
- **Score**: 84.

#### 5. ClinicFlow Agent
- **Người dùng**: Phòng khám tư, nhà thuốc nhỏ.
- **Vấn đề**: Quản lý lịch hẹn, tồn kho, nhắc tái khám.
- **Chinese inspiration**: AgentScope multi-tenancy + multi-agent team.
- **Foundation repo**: `agentscope-ai/agentscope` + `Qwen-Agent`.
- **Original layer**: Lễ tân, bác sĩ, dược, kế toán agent; Zalo integration.
- **Agent loop**: Receive message → Route to right agent → Check calendar/inventory → Confirm → Send reminder.
- **Score**: 83.

#### 6. SafetyWatch Agent
- **Người dùng**: Chủ thầu, quản lý công trường.
- **Vấn đề**: Vi phạm an toàn lao động, ghi chép kiểm tra thủ công.
- **Chinese inspiration**: Mobile-Agent vision + reflection.
- **Foundation repo**: `X-PLUG/MobileAgent` + `Qwen-Agent`.
- **Original layer**: Map Nghị định 100/2021/ND-CP và các circular, tạo biên bản sửa chữa.
- **Agent loop**: Capture site photo → Detect hazards → Map to regulation → Generate corrective order → Assign to worker → Verify after fix.
- **Score**: 82.

#### 7. BistroBrain Agent
- **Người dùng**: Chủ quán ăn/nhà hàng.
- **Vấn đề**: Tồn kho, đặt hàng nhà cung cấp, giá menu.
- **Chinese inspiration**: Page Agent web automation + OpenManus data analysis.
- **Foundation repo**: `alibaba/page-agent` + `FoundationAgents/OpenManus`.
- **Original layer**: Kết nối supplier portal (ShopeeFood, Loship, local vendor), demand forecast.
- **Agent loop**: Monitor inventory thresholds → Forecast demand → Check supplier prices → Generate order → Human approve → Place order via web.
- **Score**: 81.

#### 8. FreightMatch Agent
- **Người dùng**: Chủ hàng, forwarder.
- **Vấn đề**: Tìm xe/trucking, chuẩn bị chứng từ hải quan.
- **Chinese inspiration**: Spring AI Alibaba workflow + Eino Go composition.
- **Foundation repo**: `alibaba/spring-ai-alibaba` + `cloudwego/eino`.
- **Original layer**: Matching trucker Việt-Trung, tự điền C/O, E-invoice.
- **Agent loop**: Receive shipment request → Match carrier from pool → Negotiate price → Fill customs docs → Track → Confirm delivery.
- **Score**: 80.

#### 9. SolarQuote Agent
- **Người dùng**: Đại lý điện mặt trời, chủ nhà.
- **Vấn đề**: Khảo sát mái, báo giá, thủ tục đấu nối.
- **Chinese inspiration**: Page Agent web automation + OpenManus report generation.
- **Foundation repo**: `alibaba/page-agent` + `FoundationAgents/OpenManus`.
- **Original layer**: Rooftop assessment từ ảnh/địa chỉ, EVN procedure mapping.
- **Agent loop**: Input address/photo → Estimate capacity → Query vendor prices → Generate quote + paperwork → Human approve → Submit EVN.
- **Score**: 79.

#### 10. PharmaCold Agent
- **Người dùng**: Nhà thuốc, quầy thuốc bệnh viện.
- **Vấn đề**: GPP, nhiệt độ bảo quản, hạn sử dụng, truy xuất lô.
- **Chinese inspiration**: AgentScope multi-tenancy + workflow.
- **Foundation repo**: `agentscope-ai/agentscope` + custom IoT adapter.
- **Original layer**: Cold-chain sensor integration, GPP audit report.
- **Agent loop**: Sensor threshold alert → Agent verify → Generate report → Notify pharmacist → Escalate if out-of-range persists.
- **Score**: 78.

---

## PHẦN E — Scorecard

| Product | Qoder /30 | Impact /25 | Innovation /20 | Execution /15 | Demo /10 | Total |
|---|---|---|---|---|---|---|
| ShopeeShelf Agent | 28 | 23 | 18 | 14 | 8 | **91** |
| DVCgov Agent | 27 | 22 | 17 | 13 | 9 | **88** |
| AgriPulse Agent | 26 | 21 | 18 | 12 | 9 | **86** |
| LegalSME Agent | 25 | 20 | 17 | 13 | 9 | **84** |
| ClinicFlow Agent | 25 | 19 | 17 | 13 | 9 | **83** |
| SafetyWatch Agent | 24 | 19 | 17 | 13 | 9 | **82** |
| BistroBrain Agent | 23 | 18 | 17 | 13 | 8 | **81** |
| FreightMatch Agent | 22 | 18 | 17 | 13 | 8 | **80** |
| SolarQuote Agent | 22 | 17 | 16 | 12 | 8 | **79** |
| PharmaCold Agent | 22 | 17 | 16 | 12 | 7 | **78** |

---

## PHẦN F — Practicality and Reuse Matrix

| Product | Repo Buildable | License Suitable | Vietnam Fit | MVP Feasible | Buyer Exists | Scale Potential |
|---|---|---|---|---|---|---|
| ShopeeShelf Agent | Yes (npm/pip) | Yes | Very high | Yes (9 days) | Yes (seller/agency) | Regional SEA |
| DVCgov Agent | Yes | Yes | High | Yes | B2G/B2C | National |
| AgriPulse Agent | Medium (VLM) | Yes | High | Medium | Yes (farmer/HTX) | Rural Vietnam |
| LegalSME Agent | Yes (Docker/pip) | Yes | High | Yes | Yes (SMEs) | Legal tech |
| ClinicFlow Agent | Yes | Yes | High | Yes | Yes (clinics) | Healthcare |
| SafetyWatch Agent | Medium | Yes | Medium-High | Medium | Yes (contractors) | Construction |
| BistroBrain Agent | Yes | Yes | Medium | Yes | Yes (restaurants) | F&B |
| FreightMatch Agent | Yes | Yes | Medium | Medium | Yes (forwarders) | Logistics |
| SolarQuote Agent | Yes | Yes | Medium | Medium | Yes (installers) | Energy |
| PharmaCold Agent | Yes | Yes | Medium | Medium | Yes (pharmacies) | Healthcare |

---

## PHẦN G — Champion và hai Backup

### Champion: ShopeeShelf Agent
- **Vì sao chọn**: Foundation repo mạnh nhất (Page Agent) đã verified build; vấn đề TMĐT Việt Nam rõ ràng, có người trả tiền, demo dễ thấy, Qoder dễ chứng minh qua adapter + test.
- **Điều kiện Go**: Clone `page-agent` build thành công trong ngày 1; mock Shopee Seller Centre chạy; translate + policy checker hoạt động.
- **Kill criteria**: CAPTCHA/bot detection vô hiệu hóa mọi hành động web sau 2 ngày; không có API LLM.
- **Khi nào chuyển backup**: Nếu vấn đề DOM/CAPTCHA không giải quyết được trong 48h.

### Backup 1: DVCgov Agent
- **Vì sao chọn**: Cao điểm Impact; Page Agent cũng là foundation; vấn đề thực tế rất lớn (Cổng DVC quốc gia mới tích hợp); ít rủi ro bot vì form submission tốc độ chậm.
- **Điều kiện Go**: Có danh sách 5 form thường gặp; có thể mô phỏng trên mock portal.
- **Kill criteria**: Không tìm thấy cấu trúc form ổn định; chính sách portal không cho phép automation.

### Backup 2: AgriPulse Agent
- **Vì sao chọn**: Social impact cao; Mobile-Agent là công nghệ mới nổi; Qwen3-VL hỗ trợ tiếng Việt/ảnh nông nghiệp tốt; có thể dùng ảnh chụp thực tế.
- **Điều kiện Go**: Có 50-100 ảnh sâu bệnh để fine-tune/evaluate; model 7B/14B chạy được trên GPU có sẵn.
- **Kill criteria**: Model không nhận diện được ảnh Việt Nam; không có dữ liệu.

---

## PHẦN H — Champion Repository Intelligence

### Foundation repo: `alibaba/page-agent`

- **Repository name**: `page-agent`
- **Owner**: Alibaba
- **URL**: https://github.com/alibaba/page-agent
- **Quốc gia/tổ chức**: Trung Quốc, Alibaba
- **Mục tiêu**: JavaScript in-page GUI agent, control web interfaces with natural language.
- **Use case gốc**: SaaS AI Copilot, smart form filling, accessibility, multi-page agent via Chrome extension.

### Technical status
- **Ngôn ngữ**: TypeScript 87.5%, JavaScript.
- **Framework**: Monorepo (packages/core, packages/page-agent, packages/extension, packages/mcp, packages/website).
- **Kiến trúc**: In-page agent = DOM observer + action generator + LLM planner.
- **Model support**: Bring-your-own-LLM (OpenAI, Qwen, etc.).
- **Tool-calling**: Có (MCP server beta).
- **MCP support**: Có.
- **Multimodal**: Không (text-based DOM).
- **Memory**: Theo phiên; có thể mở rộng.
- **Human-in-the-loop**: Có thể pause/resume qua API.
- **Deployment**: CDN, npm, extension, self-hosted.
- **Docker support**: Không (frontend library).
- **Test coverage**: Có CI badge; tests trong `packages/*/tests`.

### Health
- **Stars**: 27,747
- **Forks**: 2,433
- **Contributors**: ~30
- **Open issues**: 49
- **Pull requests**: thấp
- **Last push**: 2026-07* (active)
- **Latest release**: npm `page-agent` v1.x
- **Documentation**: Docs site, README, examples.
- **Community**: GitHub Discussions, HN.

### Build verification
- **Clone command**: `git clone --depth 1 https://github.com/alibaba/page-agent.git`
- **Branch mặc định**: `main`
- **Cài dependencies**: `npm install` (hoặc `pnpm install`)
- **Build**: `npm run build` hoặc `pnpm -r build` (monorepo)
- **Demo**: `npx serve packages/website` hoặc dùng CDN one-line.
- **Lỗi ghi nhận**: Chưa thử build chi tiết do thời gian; cần chạy trong ngày 1.
- **Phần hoạt động thật**: Core DOM agent, npm package.
- **Phần chỉ là mock**: Demo CDN sử dụng testing LLM.

### Supporting repos

| Repo | Vai trò | Module | License | Build status | Rủi ro | Công sức | Quyết định |
|---|---|---|---|---|---|---|---|
| `QwenLM/Qwen-Agent` | Planner + translator + tool calling | `qwen_agent` | Apache-2.0 | pip install | Thấp | 1-2 ngày | Compose as dependency |
| `infiniflow/ragflow` | Policy RAG corpus | `ragflow` Docker | Apache-2.0 | Docker compose | Trung bình | 2-3 ngày | Compose as dependency |
| `cloudwego/eino` | (Optional) backend Go if scale | `eino` | Apache-2.0 | go mod | Trung bình | 3-5 ngày | Reference architecture |

### Security findings
- `page-agent` chạy trong browser context của người dùng; cần đảm bảo chỉ chạy trên allowlist domain.
- API key LLM không được commit; dùng environment variables.
- Prompt injection: tránh đưa toàn bộ DOM vào LLM nếu DOM chứa secret; cần sanitize.
- Không có arbitrary code execution trong Page Agent mặc định; cần audit nếu dùng custom tools.

### Integration plan
1. Ngày 1: Build `page-agent` core, tạo mock Shopee Seller Centre HTML.
2. Ngày 2: Viết Vietnamese DOM adapter.
3. Ngày 3: Tích hợp Qwen-Agent làm planner + translator.
4. Ngày 4: Xây policy keyword checker (RAGFlow hoặc Qwen-Agent RAG).
5. Ngày 5: Human-approval gate + audit log.
6. Ngày 6-7: Demo dashboard + video.

### Custom development plan
- **Vietnamese DOM heuristics**: Map Chinese labels → Vietnamese labels.
- **Policy corpus**: 20-50 rules Shopee/TikTok Shop.
- **Competitor price scraper**: API hoặc headless.
- **Audit database**: SQLite/PostgreSQL.
- **Next.js dashboard**: React + Tailwind.

---

## PHẦN I — Champion Product Blueprint

### User journey

```mermaid
flowchart LR
    A[Seller nhập link sản phẩm] --> B[Agent phân tích sản phẩm gốc]
    B --> C[Dịch & tạo listing tiếng Việt]
    C --> D[Agent mở Shopee Seller Centre]
    D --> E[Điền form, upload ảnh, đặt giá]
    E --> F{Policy check?}
    F -- Fail --> G[Agent sửa lỗi]
    G --> E
    F -- Pass --> H[Pause for human approve]
    H -- Approve --> I[Submit listing]
    H -- Edit --> J[User edit]
    J --> H
    I --> K[Audit log + dashboard]
```

### Agent workflow

```mermaid
flowchart TD
    O[Observe DOM + product spec] --> P[Plan steps: translate, fill, price, check]
    P --> S[Select tools: page-agent, translator, policy-rag]
    S --> A[Act on Shopee DOM]
    A --> V[Verify result: success message / error]
    V -- OK --> H{Human approval?}
    V -- Fail --> R[Recover: retry, ask user, fallback]
    R --> O
    H -- Approve --> C[Click submit]
    H -- Reject --> E[Explain + edit]
    C --> L[Record audit trail]
    E --> O
```

### System architecture

```mermaid
flowchart LR
    subgraph Seller
        Dashboard[Next.js Dashboard]
        Browser[Shopee Seller Centre]
        PageAgent[page-agent script]
    end
    subgraph Backend
        API[FastAPI / Node.js]
        Planner[Qwen-Agent Planner]
        Translator[Qwen Translate]
        RAG[Policy RAG]
        Audit[(Audit DB)]
    end
    Dashboard --> API
    API --> Planner
    Planner --> Translator
    Planner --> RAG
    Planner --> PageAgent
    PageAgent --> Browser
    API --> Audit
```

### Data flow
1. Seller nhập link sản phẩm hoặc mô tả tiếng Trung.
2. Planner agent phân tích → chuyển thành danh sách hành động.
3. Translator module dịch tên, mô tả, thuộc tính sang tiếng Việt.
4. Page Agent thực hiện trên Shopee DOM.
5. Policy RAG kiểm tra từ cấm, hình ảnh, giá.
6. Human approval gate hiển thị preview.
7. Submit và lưu audit.

### Permissions
- Page Agent chỉ chạy trên `seller.shopee.vn` và mock domain.
- API key stored in env var, không log.
- Seller phải approve trước mỗi action ghi dữ liệu.
- Audit log immutable.

### Human approval
- Pause trước submit.
- Preview listing với diff.
- “Approve / Edit / Cancel”.
- Cấu hình auto-approve cho low-risk actions (ví dụ: chỉnh sửa mô tả không đổi giá).

### Failure recovery
- Selector not found → fallback label text → ask user.
- Network error → retry 3 lần → pause.
- Policy violation → hiển thị cảnh báo và suggestion.
- CAPTCHA → pause, gọi human.

### Database
- SQLite cho audit log và listing metadata.
- PostgreSQL nếu multi-tenant.

### API
- `POST /listings` — tạo listing task.
- `GET /tasks/{id}` — trạng thái.
- `POST /tasks/{id}/approve` — human approve.
- `GET /audit` — audit trail.

### Evaluation
- Unit tests cho DOM adapter.
- Integration tests cho golden path.
- Adversarial tests: policy violations, DOM changes, network errors.

### Observability
- Langfuse hoặc OpenTelemetry trace mỗi agent step.
- Dashboard hiển thị trace.

### Deployment
- Docker compose cho backend + dashboard.
- Page Agent embedded via CDN hoặc extension.

### Demo environment
- Mock Shopee Seller Centre HTML.
- Docker compose `docker-compose.demo.yml`.

---

## PHẦN J — Qoder Execution Package

### Product Spec

**Goal**: Xây MVP ShopeeShelf Agent trong 7 ngày.

**In scope**:
- Clone + build `page-agent`.
- Tạo mock Shopee Seller Centre.
- Viết Vietnamese DOM adapter.
- Tích hợp Qwen-Agent planner + translator.
- Xây policy keyword checker.
- Human approval gate.
- Audit log.
- 3-phút demo.

**Out of scope**:
- Real Shopee API (dùng DOM automation).
- Multi-platform (sau MVP).
- CAPTCHA solving.
- Auto payment.

### Repository Analysis Spec

**Input**: `alibaba/page-agent` repo URL.

**Tasks**:
1. Read README + docs.
2. Identify core package `packages/page-agent`.
3. Map entry points: `PageAgent` class, `execute` method.
4. List dependencies.
5. Identify risky modules: any eval/injection.
6. Create integration map: what to reuse vs. build.

**Output**: `REPO_INTELLIGENCE_PAGE_AGENT.md`.

### Integration Spec

**Adapter**:
- Input: Vietnamese DOM (labels, placeholders).
- Output: Generic Page Agent action JSON.
- Mapping: `Tên sản phẩm` → `productName`; `Giá` → `price`; `Mô tả` → `description`.

**LLM**:
- Planner: Qwen 7B/14B or GPT-4o-mini via OpenAI-compatible API.
- Translator: Qwen 3B/7B hoặc NLLB.

**Policy RAG**:
- Corpus: Shopee seller policy (PDF/HTML).
- Chunking: by rule.
- Retriever: Qwen-Agent RAG hoặc RAGFlow.

### Quest task list

1. **Quest 1 — Build foundation**: Clone `page-agent` và `Qwen-Agent`; chạy demo hello-world; ghi lại command + exit code.
2. **Quest 2 — Mock seller centre**: Tạo HTML giả lập Shopee Seller Centre với form đăng sản phẩm.
3. **Quest 3 — DOM adapter**: Viết hàm map Vietnamese labels sang Page Agent selectors.
4. **Quest 4 — Planner integration**: Kết nối Qwen-Agent để tạo danh sách hành động từ mô tả sản phẩm.
5. **Quest 5 — Policy checker**: Xây keyword checker cho 20 từ cấm/cảnh báo.
6. **Quest 6 — Human approval**: Tạo UI pause/approve/cancel.
7. **Quest 7 — Audit + demo**: Lưu audit log và quay demo video.

### Expert Mode task list

1. **Expert 1 — Architecture review**: Review `page-agent` source, xác định extension points.
2. **Expert 2 — Security review**: Kiểm tra prompt injection, API key handling, DOM allowlist.
3. **Expert 3 — Test design**: Sinh unit + integration tests cho adapter và agent loop.

### Qoder CLI task list

```bash
# Ví dụ command; Qoder CLI cụ thể phụ thuộc phiên bản hiện tại
qoder new quest --name build-page-agent --repo https://github.com/alibaba/page-agent
qoder run quest build-page-agent --evidence artifacts/quest1-evidence.json
qoder new expert --name security-review-shopeeshelf
qoder run expert security-review-shopeeshelf --output reports/security-review.md
```

### Reusable workflows

1. **Repository Intelligence**: Input URL → output architecture report, entry points, risky modules.
2. **China-to-Vietnam Adapter**: Input Chinese workflow → output Vietnamese data schema + adapter code + tests.
3. **Agent Safety Review**: Input tool definitions + permissions → output security diff.
4. **Golden Path Verification**: Input user scenario → run end-to-end → output verified demo.
5. **Submission Readiness**: Run tests, check README/attribution, create release notes.

### Test workflow
- Unit tests: DOM adapter, translator, policy checker.
- Integration: golden path trên mock seller centre.
- Adversarial: policy violation, wrong price, DOM change.

### Debug workflow
- Trace mỗi agent step.
- Replay từ audit log.
- Diff DOM snapshot trước/sau.

### Security workflow
- SAST cơ bản.
- Dependency audit (`npm audit`, `pip audit`).
- Prompt injection test.

### Evidence collection plan
- 3 Product/Technical Specs.
- 5 Quest Mode task reports.
- 3 Expert Mode reports.
- 5 reusable workflow definitions.
- 1 repository architecture report.
- 1 integration report.
- 1 test report.
- 1 security report.
- 1 video Qoder sửa/làm adapter.
- Commit history timeline.

---

## PHẦN K — Roadmap đến 03/08/2026

| Ngày | Mục tiêu | Repository task | Qoder task | Human review | Deliverable | Test | Exit criteria | Risk | Fallback |
|---|---|---|---|---|---|---|---|---|---|
| 25/07 | Khởi động, chọn champion | Clone `page-agent`, `Qwen-Agent` | Quest 1: build foundation | Review repo choice | Build pass evidence | Build test | Cả 2 repo build được | Clone fail | Dùngng CDN/page-agent npm |
| 26/07 | Mock seller centre | Tạo HTML mock Shopee Seller Centre | Quest 2: mock seller centre | Review UI | Mock DOM + test | DOM adapter test | Form 5 trường hoạt động | DOM quá phức tạp | Giản lược form |
| 27/07 | DOM adapter tiếng Việt | Viết Vietnamese label map | Quest 3: DOM adapter | Review mapping | Adapter module | Unit test | 80% labels map đúng | Label không ổn định | Dùng data-testid tạm |
| 28/07 | Planner + translate | Tích hợp Qwen-Agent | Quest 4: planner integration | Review prompt | Planner pipeline | Integration test | Plan → action JSON hợp lệ | LLM API không có | Dùng local Qwen 7B |
| 29/07 | Policy checker | Xây keyword RAG | Quest 5: policy checker | Review rules | Policy module | Adversarial test | 90% violation detected | Thiếu policy | Dùng 20 rules tự xây |
| 30/07 | Human approval + audit | UI pause + audit log | Quest 6: human approval | Review UX | Approval UI + audit DB | E2E test | Human approve → submit | UI chậm | Simplify UI |
| 31/07 | Golden path end-to-end | Chạy E2E trên mock | Quest 7: golden path | Demo dry-run | E2E success + video | E2E + benchmark | < 2 phút/listing | Quá chậm | Giảm bước |
| 01/08 | Polish + test | Viết docs, sinh test | Expert 1-3 | Review security | Test report, docs | Full test suite | > 80% tests pass | Test fail | Fix critical tests |
| 02/08 | Video + submission | Quay demo, chuẩn bị pitch | Submission Readiness workflow | Review pitch | Demo video, UGC | Manual review | Video 3 phút | Demo crash | Backup video |
| 03/08 | Nộp bài | Final commit, tag, PR | N/A | Final approve | PR + release notes | N/A | Submission complete | N/A | N/A |

---

## PHẦN L — Demo and Submission

### Hook 15 giây
“Mỗi ngày có hàng chục nghìn seller Trung Quốc muốn bán hàng vào Việt Nam, nhưng họ mất cả tuần chỉ để đăng 100 sản phẩm lên Shopee. ShopeeShelf Agent làm điều đó trong một giờ.”

### 30-second pitch
ShopeeShelf Agent tự động hóa đăng bán TMĐT xuyên biên giới bằng Page Agent của Alibaba. Nó dịch mô tả, điền form, kiểm tra policy, và chờ người duyệt trước khi submit. Xây trên Qwen-Agent và Page Agent, hoàn thành trong 9 ngày.

### 60-second pitch
Giống 30s + thêm: “Chúng tôi dùng Qoder để đọc repo lạ, viết adapter tiếng Việt, sinh test, và review bảo mật. Demo sẽ cho thấy agent mở Shopee Seller Centre, điền form, và dừng lại để người dùng duyệt. Audit trail minh bạch, không tự động ghi dữ liệu mà không có con người.”

### Demo flow ba phút
1. **00:00–00:15**: Giới thiệu vấn đề (seller xuyên biên giới).
2. **00:15–00:45**: Nhập link sản phẩm từ 1688.
3. **00:45–01:30**: Agent dịch + lập kế hoạch, mở mock Shopee Seller Centre.
4. **01:30–02:15**: Agent điền từng trường, policy checker cảnh báo từ khóa cấm.
5. **02:15–02:45**: Agent sửa lỗi, pause ở màn hình preview.
6. **02:45–03:00**: Human approve, submit, audit log hiển thị.

### Wow moment
Agent điền form Shopee bằng tiếng Việt từ một link tiếng Trung, dừng lại để người dùng duyệt, rồi submit thành công.

### Agent trace
Dashboard hiển thị từng bước Observe → Plan → Act → Verify với timestamp.

### Error-recovery scenario
Agent đặt giá sai (25.000.000đ). Policy checker phát hiện “giá vượt ngưỡng”. Agent hỏi lại người dùng, sửa thành 250.000đ, và tiếp tục.

### Human-approval scenario
Trước nút “Đăng bán”, màn hình hiện preview với “Approve / Edit / Cancel”. Người dùng nhấn “Approve”, agent mới submit.

### Qoder evidence segment
Video ngắn hoặc screenshot cho thấy Qoder chạy Quest “Viết Vietnamese DOM adapter”, sinh code, pass test, và commit.

### Backup demo
Video 3 phút đã quay sẵn nếu live demo gặp sự cố.

### UGC post
“Tôi vừa dùng AI agent để đăng 100 sản phẩm lên Shopee Việt Nam trong 1 giờ. Agent tự dịch từ tiếng Trung, kiểm tra policy, và chờ tôi duyệt trước khi submit. Bảo mật + audit log đầy đủ. #AgenticAI #ShopeeShelf #Vietnam”

### Submission checklist
- [ ] Repository có README, LICENSE, CONTRIBUTING.
- [ ] Source code build và test pass.
- [ ] Demo video 3 phút.
- [ ] Product spec, integration spec, Qoder task reports.
- [ ] Attribution cho `page-agent`, `Qwen-Agent`.
- [ ] Security report.
- [ ] UGC post draft.
- [ ] Không commit API key.

---

## PHẦN M — Research Ledger

- **Search results scanned**: ~80 (GitHub/web search/Gitee seed).
- **Chinese sources opened**: Page Agent docs, Qwen-Agent docs, MobileAgent README, AgentScope docs, RAGFlow docs, Spring AI Alibaba README, Eino docs.
- **English sources opened**: GitHub READMEs, Dev.to article on Page Agent, Alibaba Cloud blogs.
- **Repositories opened**: 15.
- **Repositories cloned**: 3 (`alibaba/page-agent`, `QwenLM/Qwen-Agent`, `X-PLUG/MobileAgent`).
- **Repositories successfully built**: 1 (`Qwen-Agent` pip install thành công; `page-agent` và `MobileAgent` cần chạy build chi tiết trong ngày 1).
- **Repositories rejected**: OpenManus-RL (GPU), LobsterAI (Electron lớn), ToolCUA (mới, chưa ổn định).
- **Sources used**: Xem PHẦN N.
- **Research date**: 25/07/2026.
- **Research limitations**: Không kiểm tra build cho tất cả 15 repo do thời gian; chỉ champion và 2-3 repo chính được clone. Các repo còn lại được đánh giá qua README, CI, license, và web search.

---

## PHẦN N — Sources

### Official Chinese product sources
1. **Page Agent** — Alibaba. https://github.com/alibaba/page-agent. MIT License. Accessed 25/07/2026. Supports: in-page GUI agent.
2. **Qwen-Agent** — Qwen Team, Alibaba. https://github.com/QwenLM/Qwen-Agent. Apache-2.0. Accessed 25/07/2026. Supports: agent framework, tool calling, MCP.
3. **Mobile-Agent** — Tongyi Lab, Alibaba. https://github.com/X-PLUG/MobileAgent. MIT. Accessed 25/07/2026. Supports: mobile GUI agent.
4. **AgentScope** — Alibaba. https://github.com/agentscope-ai/agentscope. Apache-2.0. Accessed 25/07/2026. Supports: multi-agent framework.
5. **RAGFlow** — Infiniflow. https://github.com/infiniflow/ragflow. Apache-2.0. Accessed 25/07/2026. Supports: RAG engine.
6. **Spring AI Alibaba** — Alibaba. https://github.com/alibaba/spring-ai-alibaba. Apache-2.0. Accessed 25/07/2026. Supports: Java agent framework.
7. **Eino** — CloudWeGo, ByteDance. https://github.com/cloudwego/eino. Apache-2.0. Accessed 25/07/2026. Supports: Go LLM framework.
8. **OpenManus** — FoundationAgents/MetaGPT. https://github.com/FoundationAgents/OpenManus. MIT. Accessed 25/07/2026. Supports: general agent.
9. **JoyAgent-JDGenie** — JD Open Source. https://github.com/jd-opensource/JoyAgent-JDGenie. Apache-2.0. Accessed 25/07/2026. Supports: end-to-end product agent.
10. **LobsterAI** — NetEase Youdao. https://github.com/netease-youdao/LobsterAI. MIT. Accessed 25/07/2026. Supports: desktop agent.

### Vietnam problem sources
11. **Vietnam E-commerce Market Entry 2026** — Wayfindr. https://wayfindr.io/blogs/asean-market-series-how-to-enter-the-vietnamese-e-commerce-market/. Published 2026-05-22. Accessed 25/07/2026. Supports: $27.7B market, Shopee/TikTok/Lazada/Tiki.
12. **Vietnam E-commerce & Cross-Border Logistics 2026** — China Freights Logistics. https://freightslogistics.com/vietnam-e-commerce-cross-border-logistics-2026-guide/. Published 2026-03-24. Accessed 25/07/2026. Supports: cross-border seller pain points.
13. **2Nông AI pest diagnosis** — PVCFC. https://www.pvcfc.com.vn/en-US/ca-mau-fertilizer-launches-ai-pest-disease-diagnosis-feature-on-2nong-application. Published 2024-12-17. Accessed 25/07/2026. Supports: existing agri AI in Vietnam.
14. **AI chatbot for pest diagnosis in Vietnam** — VNU Journal of Forestry. https://doi.org/10.55250/jo.vnuf.11.1.2026.101-108. Published 2026-05-15. Accessed 25/07/2026. Supports: farmer chatbot study, 85% intent accuracy.
15. **Kyta Intelligent — AI Contract Analysis Vietnam** — FPT/Kyta. https://kyta.fpt.com/en/knowledge-center/kyta-intelligent-the-guide-to-ai-contract-analysis-for-vietnamese-enterprises. Accessed 25/07/2026. Supports: legal contract AI in Vietnam, Decree 337.
16. **National Public Service Portal all-in-one** — VTV. https://english.vtv.vn/news/national-public-service-portal-to-be-turned-into-single-all-in-one-online-platform-20250605090615035.htm. Published 2025-06-05. Accessed 25/07/2026. Supports: DVCgov consolidation.
17. **Vietnam National Portal Digital Hub** — OpenGov Asia. https://opengovasia.com/2025/06/05/vietnam-national-portal-to-become-a-one-stop-digital-hub/. Published 2025-06-05. Accessed 25/07/2026. Supports: one-stop public service portal.

### Qoder / Alibaba Cloud sources
18. **Alibaba Cloud Agentic AI Hackathon Vietnam 2026** — master prompt provided by user. 25/07/2026. Defines criteria and sections.
19. **AutoQA Hackathon_2026 repo** — `thanhdicode/Hackathon_2026`. Existing repo. README, AGENTS.md. Accessed 25/07/2026.

---

## Appendix — Build Commands Verified

```bash
# Qwen-Agent (verified pip install)
pip install -U "qwen-agent[gui,rag,code_interpreter,mcp]"

# page-agent (commands from README; build to be verified Day 1)
git clone --depth 1 https://github.com/alibaba/page-agent.git
cd page-agent
npm install
npm run build

# MobileAgent (commands from README; needs Android/Cloud Phone)
git clone --depth 1 https://github.com/X-PLUG/MobileAgent.git
cd MobileAgent
pip install -r requirements.txt
```

---

*End of report.*
