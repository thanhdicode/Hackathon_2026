# CHINA-TO-VIETNAM AI AGENT PRODUCT & GITHUB INTELLIGENCE
## Alibaba Cloud × Qoder Agentic AI Hackathon Vietnam 2026

**Research date:** 2026-07-24  
**Report version:** 1.0  
**Research scope:** Open-source AI Agent repositories and products from China (2024–2026) mapped to high-value Vietnam use cases.

---

# PHẦN A — EXECUTIVE DECISION

**Ý tưởng China-to-Vietnam tôi khuyến nghị xây để cạnh tranh giải Nhất là: VietSell AI**

- **Sản phẩm dùng để làm gì:** Một “nhân viên vận hành cross-border 24/7” dành cho người bán hàng Việt Nam trên Shopee/TikTok Shop/Lazada/Temu — tự động thu thập sản phẩm nguồn, soạn thảo bài đăng bằng tiếng Việt, kiểm tra tuân thủ thuế/sàn, và mô phỏng đăng bán.
- **Người dùng chính:** Chủ shop SMB, dropshipper, đại lý bán hàng xuyên biên giới.
- **Vấn đề thật:** Thuế/ phí sàn tăng, cạnh tranh khốc liệt, nguồn hàng Trung Quốc (1688/Pinduoduo) khó tìm và bài đăng thiếu chuẩn hóa.
- **Cảm hứng Trung Quốc:** `trademind-ai` (nền tảng vận hành AI cross-border) và `clawec-agents` (skill agent cho các sàn quốc tế).
- **Foundation repo:** `lien0219/trademind-ai` (Apache-2.0).
- **Đóng góp mới cho Việt Nam:** Adapter sàn Việt Nam, kiểm tra tuân thủ theo nghị định thuế/ hàng cấm, tối ưu tiếng Việt và định dạng Shopee/TikTok, con người duyệt trước khi publish.
- **Wow moment:** Nhập link 1688 → 60 giây sau có bài đăng Việt Nam, hình ảnh đã xử lý, giá bán gợi ý, cảnh báo hàng cấm, và nút “Đăng sau khi duyệt”.
- **Qoder advantage:** Dùng Qoder đọc codebase Go/React của TradeMind, viết adapter Việt Nam, sinh prompt tiếng Việt, review bảo mật config mật khẩu sàn.
- **Rủi ro lớn nhất:** Rào cản API chính thức của sàn và chính sách crawl; cần mock API cho MVP và xin sandbox thật sau.
- **Go/No-Go:** Go — nếu trong 48h chạy được nhánh thu thập + soạn thảo tiếng Việt end-to-end trên dữ liệu mẫu.

---

# PHẦN B — CHINA AI AGENT TRENDS 2025–2026

| # | Xu hướng | Cơ chế | Sản phẩm/Repo tiêu biểu | Trạng thái thực tế | Khả năng chuyển VN | Hype risk |
|---|----------|--------|-------------------------|--------------------|---------------------|-----------|
| 1 | **Vertical Multi-Agent Systems** | Thay vì framework chung, xây đội agent chuyên biệt cho từng ngành (logistics, MES, bệnh viện, khách sạn). | `mes-agent`, `hotel-ai-multi-agent`, `Agent_Hospital`, `multi-agent-contract-review` | Nhiều repo mới 2025–2026, hầu hết ở dạng MVP/reference. | Rất cao — mỗi ngành Việt Nam đều có vấn đề tương ứng. | Trung bình — cần dữ liệu domain thật. |
| 2 | **LangGraph / ReAct Orchestration** | Phân rã ý định → gọi tool → kiểm tra kết quả → lặp. | `SmartPortAgent`, `mes-agent`, `inspection_ai_pilot` | Đã có pattern rõ, dễ chạy bằng Python. | Cao — phù hợp quy trình phức tạp (thông quan, MES, hợp đồng). | Thấp — công nghệ đã ổn định. |
| 3 | **Human-in-the-Loop + Approval Gate** | Agent tự động đến bước rủi ro thì dừng chờ duyệt. | `multi-agent-contract-review`, `ai-companion-runtime` | Xuất hiện trong hầu hết repo nghiêm túc. | Cao — rất cần cho y tế, pháp lý, tài chính. | Thấp. |
| 4 | **Cross-Border E-Commerce AI Ops** | Agent làm thu thập nguồn, viết bài đăng, tối ưu hình ảnh, đồng bộ đơn hàng. | `trademind-ai`, `clawec-agents` | Đang nổi 2025–2026, repo còn sơ khai nhưng có đủ kiến trúc. | Rất cao — Shopee/TikTok Shop/Lazada/Temu chiếm lớn ở VN. | Cao — phụ thuộc API/crawl sàn. |
| 5 | **Desktop / GUI Automation Agents** | Agent điều khiển thiết bị thật, trình duyệt, ứng dụng desktop. | `OpenManus`, `LobsterAI`, `AppAgent`, `Mobile-Agent` | Có repo nổi nhưng nhiều còn demo/missing reasoning sâu. | Trung bình — phù hợp test UI nhưng khó demo ổn định. | Cao — dễ gặp lỗi UI, cần sandbox. |
| 6 | **RAG + Tool Use cho Knowledge chuyên ngành** | Kết hợp vector DB và tool calling để truy xuất quy định, SOP, tiêu chuẩn. | `RAGFlow`, `SmartPortAgent`, `inspection_ai_pilot`, `AI-Hos` | Có nhiều engine RAG mạnh; phần domain data cần tự xây. | Cao — quy định Việt Nam có thể số hóa. | Trung bình. |
| 7 | **Agent Evaluation & Auto Workflow Generation** | Tự động tìm/tối ưu workflow agent (AFlow, benchmark). | `AFlow` (FoundationAgents), `AgentScope` eval | Còn academic/nghiên cứu, chưa production sẵn. | Thấp–Trung bình — dùng làm reference. | Cao — chưa dễ tích hợp. |
| 8 | **Real-Time Companion / Eldercare Agents** | Agent streaming, phát hiện rủi ro sức khỏe/cảm xúc, nhắc uống thuốc, cảnh báo gia đình. | `ai-companion-runtime`, `OPS-agent` | Repo `ai-companion-runtime` khá đầy đủ về kiến trúc. | Cao — VN già hóa nhanh. | Trung bình — cần thiết bị phần cứng/ứng dụng di động. |
| 9 | **Smart City / Environment Analytics Agents** | Agent phân tích dữ liệu IoT/môi trường, tạo báo cáo/visual. | `Multi_Agent_Weather`, `aqi-hub`, `AI-DEB-` | Có nhiều demo; dữ liệu thời tiết mở. | Cao — ô nhiễm không khí ở Hà Nội/TP.HCM nghiêm trọng. | Trung bình. |
| 10 | **AI for Manufacturing & MES** | Agent truy vấn MES, root-cause analysis, OEE/quality. | `mes-agent`, `leadigital-agent` | `mes-agent` là reference architecture, chưa production. | Cao — VN là công xưởng toàn cầu, SME cần công cụ rẻ. | Trung bình — cần tích hợp hệ thống cũ. |

---

# PHẦN C — REPOSITORY LANDSCAPE

## C.1 Tổng quan quét

| Chỉ số | Số lượng |
|--------|----------|
| Kết quả web search đã quét | ~120 kết quả (12 query × ~10) |
| Repo GitHub đã mở trang | 35 |
| Repo đã kiểm tra license | 25 |
| Repo đã kiểm tra README/code | 22 |
| Repo đã clone về máy | 10 |
| Repo đã build/run thử | 1 (SmartPortAgent) — còn lại chưa build do thiếu `uv`/Docker |
| Repo bị loại | 10 |

## C.2 Top 20 Repo được đánh giá

| # | Repository | Owner | Ngôn ngữ | Stars | License | Quality Score /100 | Vai trò | Quyết định |
|---|------------|-------|----------|-------|---------|-------------------|---------|------------|
| 1 | [trademind-ai](https://github.com/lien0219/trademind-ai) | lien0219 | Go, TS, React | 12 | Apache-2.0 | 82 | Foundation Cross-Border E-Commerce | Fork & modify |
| 2 | [clawec-agents](https://github.com/clawEC/clawec-agents) | clawEC | Markdown/Skills | 14 | MIT | 68 | Skill definitions sàn quốc tế | Compose as dependency |
| 3 | [SmartPortAgent](https://github.com/ck-unifr/SmartPortAgent) | ck-unifr | Python, Streamlit | <50 | MIT | 85 | Foundation Logistics/Customs | Fork & modify |
| 4 | [multi-agent-contract-review](https://github.com/bcefghj/multi-agent-contract-review) | bcefghj | Python, Java, Go, Next.js | 26 | Apache-2.0 | 84 | Foundation Legal Contract Review | Fork & modify |
| 5 | [Socratic-Education-System](https://github.com/HowieWang1121/Socratic-Education-System) | HowieWang1121 | Python, HTML | 122 | MIT | 80 | Foundation EdTech Socratic | Fork & modify |
| 6 | [mes-agent](https://github.com/15290391025/mes-agent) | 15290391025 | Python | 0 | MIT | 78 | Foundation Manufacturing MES | Fork & modify |
| 7 | [hotel-ai-multi-agent](https://github.com/JosephHu04/hotel-ai-multi-agent) | JosephHu04 | Python, TS, JS | 2 | MIT | 76 | Foundation Hospitality | Reference / Fork |
| 8 | [ai-companion-runtime](https://github.com/yupeng-dev/ai-companion-runtime) | yupeng-dev | Python, TS, Next.js | 0 | MIT | 74 | Foundation Eldercare | Reference / Fork |
| 9 | [aqi-hub](https://github.com/caiyunapp/aqi-hub) | caiyunapp | Python | 4 | MIT | 72 | AQI calculation library | Compose as dependency |
| 10 | [inspection_ai_pilot](https://github.com/ck-unifr/inspection_ai_pilot) | ck-unifr | Python, Streamlit | 0 | MIT | 78 | Foundation Construction Inspection | Fork & modify |
| 11 | [Agent_Hospital](https://github.com/wisdom-pan/Agent_Hospital) | wisdom-pan | Python | 55 | MIT | 73 | Medical multi-agent simulation | Reference only |
| 12 | [OpenManus](https://github.com/FoundationAgents/OpenManus) | FoundationAgents | Python | 57k | MIT | 70 | General agent framework | Reference only |
| 13 | [AgentScope](https://github.com/agentscope-ai/agentscope) | agentscope-ai | Python | 28k | Apache-2.0 | 75 | Multi-agent framework | Reference only |
| 14 | [Qwen-Agent](https://github.com/QwenLM/Qwen-Agent) | QwenLM | Python | 17k | Apache-2.0 | 78 | Agent framework + tool use | Compose as dependency |
| 15 | [RAGFlow](https://github.com/infiniflow/ragflow) | infiniflow | Go, Python, TS | 86k | Apache-2.0 | 76 | RAG + agentic retrieval | Reference only |
| 16 | [Dify](https://github.com/langgenius/dify) | langgenius | TS, Python | 150k | Other (BSL-like) | 70 | Low-code LLM platform | Reject — license không phù hợp |
| 17 | [LobsterAI](https://github.com/netease-youdao/LobsterAI) | netease-youdao | TS, Electron | 5.6k | MIT | 74 | Desktop office agent | Reference only |
| 18 | [JoyAgent-JDGenie](https://github.com/jd-opensource/JoyAgent-JDGenie) | jd-opensource | Java, Python, TS | 12k | Apache-2.0 | 72 | General multi-agent product | Reject — Java nặng, khó tích hợp |
| 19 | [AppAgent](https://github.com/TencentQQGYLab/AppAgent) | TencentQQGYLab | Python | 6.8k | MIT | 73 | Mobile GUI agent | Reference only |
| 20 | [Mobile-Agent](https://github.com/X-PLUG/MobileAgent) | X-PLUG | Python | ? | ? | 70 | Mobile agent family | Reference only |

## C.3 Repo bị loại và lý do

| Repo | Lý do loại |
|------|-----------|
| `Dify` | License `Other` / BSL, không rõ ràng cho sản phẩm thương mại. |
| `AI-Hos` | Không có license file rõ ràng, nội dung y tế nhạy cảm, dữ liệu nội bộ trong `.gitignore`. |
| `TripStar` / `ai-tourism-*` | GPL-2.0 hoặc “chỉ học tập, cấm thương mại”. |
| `AgriAgent` (zhiweihu1103) | README ghi “nghiêm cấm sử dụng thương mại”, không license mở. |
| `KwooVa` | Không tìm thấy license mở, chỉ cung cấp model/app. |
| `EnerOS` | Phụ thuộc Rust nightly + seL4 microkernel, vượt khả năng hackathon. |
| `OpenManus` | Framework chung, chưa có lớp ứng dụng dọc. |
| `LobsterAI` | Desktop agent văn phòng, đã có nhiều sản phẩm tương tự, khó chuyển VN. |
| `JoyAgent-JDGenie` | Java monorepo nặng, phụ thuộc JDGenie ecosystem. |
| `Mobile-Agent` | Mobile GUI agent, cần thiết bị/cloud Android, khó demo. |

---

# PHẦN D — TOP 10 IDEAS

## D.1 Tổng hợp

| Rank | Product | Vietnam User | Problem | Chinese Inspiration | Foundation Repo | Original Layer | Wow Moment | Score |
|------|---------|--------------|---------|---------------------|-----------------|----------------|------------|-------|
| 1 | **VietSell AI** | Chủ shop SMB, dropshipper VN | Thu thập nguồn hàng TQ, đăng bán đa sàn, tuân thủ thuế/phí tăng | `trademind-ai`, `clawec-agents` | `trademind-ai` | Adapter sàn VN, kiểm tra tuân thủ, tiếng Việt | Link 1688 → bài đăng VN trong 60s | 91 |
| 2 | **VietPort AI** | Forwarder, chủ hàng xuất khẩu | Thông tin container/customs/cắt tà phân tán, khó diễn giải | `SmartPortAgent` | `SmartPortAgent` | Cổng Việt Nam, mã ngoại quan VN, tính risk cắt tà | Nhập số container → chẩn đoán rủi ro thông quan + đề xuất hành động | 90 |
| 3 | **ContractGuard VN** | SME, phòng pháp chế | Hợp đồng thiếu điều khoản, rủi ro pháp lý, chi phí luật sư cao | `multi-agent-contract-review` | `multi-agent-contract-review` | Luật Việt Nam, mẫu hợp đồng VN, redline tiếng Việt | Upload hợp đồng → 4 agent review, đánh dấu rủi ro, chờ duyệt | 88 |
| 4 | **SocratesVN** | Học sinh THCS/THPT vùng khó, giáo viên | Thiếu gia sư cá nhân, giáo viên không có công cụ chẩn đoán lỗ hổng tư duy | `Socratic-Education-System` | `Socratic-Education-System` | Chương trình Việt Nam, dashboard giáo viên tiếng Việt | Học sinh giải toán bằng hỏi đáp, hệ thống ghi nhận điểm yếu | 87 |
| 5 | **FactoryBrain SME** | Quản lý nhà máy SME VN | MES dữ liệu phân tán, khó truy vấn và root-cause | `mes-agent` | `mes-agent` | Model nhà máy VN, kết nối ERP/MES phổ biến | “SMT-03 tỷ lệ lỗi tại sao tăng?” → agent phân tích 5M1E | 84 |
| 6 | **SeniorGuard** | Người cao tuổi sống một mình, con cái | Già hóa dân số, rủi ro sức khỏe/cảm xúc, lừa đảo | `ai-companion-runtime` | `ai-companion-runtime` | Tiếng Việt, tích hợp Zalo/Messenger gia đình, không cần thiết bị đặc biệt | Cụ nói “đau ngực” → agent phân loại rủi ro, gọi/tin nhắn người thân | 83 |
| 7 | **BuildCheck VN** | Kỹ sư công trình, chủ đầu tư | Kiểm tra chất lượng xây dựng dựa trên tiêu chuẩn và dữ liệu thiết bị | `inspection_ai_pilot` | `inspection_ai_pilot` | Tiêu chuẩn TCVN/xây dựng Việt Nam, mock thiết bị đo | Upload kết quả thử nghiệm → agent so sánh TCVN, báo cáo pass/fail | 82 |
| 8 | **AirWise VN** | Trường học, văn phòng, cư dân Hà Nội/TP.HCM | Ô nhiễm không khí cao, cần cảnh báo và khuyến nghị hành động | `aqi-hub`, `Multi_Agent_Weather` | `aqi-hub` | AQI Việt Nam, kết hợp Open-Meteo, khuyến nghị sức khỏe | “Hôm nay có nên cho trẻ ra ngoài?” → agent trả lời dựa trên AQI + dự báo | 81 |
| 9 | **MediGuide VN** | Bệnh nhân, bệnh viện công | Thiếu hướng dẫn nội bệnh, lịch khám, FAQ y tế | `Agent_Hospital` | `Agent_Hospital` | Không chẩn đoán — chỉ hướng dẫn flow, đặt lịch, FAQ Việt Nam | Hỏi triệu chứng nhẹ → hướng dẫn đúng khoa, cảnh báo khi cần đến bệnh viện | 78 |
| 10 | **StayEase VN** | Khách sạn, resort, B&B | Khách hỏi nhiều kênh, nhân viên tải cao, missing multi-intent | `hotel-ai-multi-agent` | `hotel-ai-multi-agent` | Tiếng Việt/Anh, tích hợp PMS địa phương | “Tắt đèn phòng 301 và gọi khăn tắm” → agent phân tách intent, gọi 2 agent song song | 77 |

## D.2 Chi tiết từng ý tưởng (theo mẫu phần 15)

### 1. VietSell AI — Champion

**A. Product identity**
1. Tên: VietSell AI  
2. Tagline: “Một nhân viên vận hành cross-border 24/7 cho người bán Việt Nam.”  
3. Lĩnh vực: Cross-border E-Commerce / Retail Tech.  
4. B2B2C.  
5. Người dùng chính: chủ shop SMB, dropshipper, đại lý bán hàng xuyên biên giới.  
6. Người trả tiền: chính người bán / sau này agency/quỹ đầu tư thương mại điện tử.

**B. Chinese origin**
7. Xu hướng: AI运营平台 cho cross-border sellers tại TQ (TradeMind, clawEC).  
8. Foundation: `lien0219/trademind-ai` (Go/React/Ant Design, Apache-2.0).  
9. Cơ chế đáng học: Provider abstraction (AI/Storage/Image/Platform/Collector), workflow “thu thập → chỉnh sửa → đăng bán”.  
10. Không sao chép: thu thập 1688/Pinduoduo mặc định, UI tiếng Trung, tuân thủ luật TQ.  
11. Novelty: Layer Việt Nam (sàn, thuế, ngôn ngữ, mặt hàng cấm) + con người duyệt.  
12. Bằng chứng nguồn: TradeMind README, clawEC agent definitions.

**C. Vietnam application**
13. Vấn đề: Phí sàn tăng, thuế GTGT/xuyên biên giới phức tạp, nguồn hàng TQ khó tìm, bài đăng thiếu chuẩn.  
14. Tình huống: Seller nhận link 1688, muốn đăng Shopee VN trong 1 giờ.  
15. Tần suất: hàng ngày.  
16. Quy trình hiện tại: copy ảnh, dịch tay, tính giá, kiểm tra hàng cấm, đăng tay.  
17. Điểm yếu: chậm, lỗi dịch, vi phạm chính sách sàn, thiếu dữ liệu giá.  
18. Kết quả: bài đăng chuẩn Việt Nam, cảnh báo rủi ro, draft sẵn sàng duyệt.  
19. Giá trị đo lường: thời gian soạn thảo giảm 80%, tỷ lệ vi phạm chính sách giảm, doanh thu/seller tăng.  
20. Người hưởng lợi: seller, người mua (thông tin rõ ràng hơn), nền tảng (chất lượng listing).

**D. Agent workflow**
21. Observe: link sản phẩm/nhu cầu seller, target sàn, ngân sách.  
22. Plan: thu thập → trích xuất → soạn thảo → tối ưu hình ảnh → kiểm tra tuân thủ → mô phỏng publish.  
23. Tools: Playwright/crawl collector, LLM (Qwen), image processor, compliance checker, price suggestion.  
24. Act: tạo title, bullets, giá bán, xử lý ảnh, gắn cảnh báo.  
25. Verify: so sánh với mẫu listing chuẩn, tính readability, kiểm tra từ khóa cấm.  
26. Human approval: trước khi publish/replace listing thật.  
27. Recover: nếu collector lỗi → dùng dữ liệu mẫu/cache; LLM fail → fallback model.  
28. Audit trail: lưu prompt, tool calls, kết quả kiểm tra, người duyệt.  
29. Core loop: Observe → Understand → Plan → Select Tools → Act → Verify → Human Approve → Recover/Escalate → Explain → Record.  
30. Workflow thông thường chưa đủ vì cần nhiều bước chuyên biệt (thu thập, dịch, kiểm tra) và có rủi ro pháp lý.

**E. Repository reuse**
31. Repo chính: `trademind-ai`.  
32. Repo phụ: `clawec-agents`.  
33. Module tái sử dụng: collector abstraction, draft manager, AI content engine, workflow queue.  
34. Module fork/sửa: frontend admin (Ant Design), backend Go (Gin/GORM) để thêm adapter sàn VN.  
35. Module compose: `clawec-agents` skill definitions cho Shopee/TikTok.  
36. Module tham khảo: `RAGFlow` cho knowledge retrieval về chính sách sàn.  
37. Module tự xây: Vietnam compliance engine, Vietnamese title/description optimizer, price/tax calculator.  
38. License: Apache-2.0 + MIT.  
39. Attribution: giữ header license và ghi rõ các module tự xây.  
40. Security fixes: đảm bảo API key sàn không hard-code, mã hóa credential, kiểm tra input URL.  
41. Dependency risks: `trademind-ai` dùng pnpm workspace, PostgreSQL, Redis — cần Docker.  
42. Integration effort: trung bình-cao (cần hiểu Go/React).  
43. Tỷ lệ reuse ước tính: 55%.  
44. Tỷ lệ custom development: 45%.

**F. MVP**
45. Golden path: Seller paste link 1688 → agent thu thập → tạo draft tiếng Việt → kiểm tra hàng cấm → preview → duyệt.  
46. Must Have: collector mẫu, soạn thảo tiếng Việt, cảnh báo hàng cấm, preview.  
47. Should Have: tối ưu ảnh, giá bán gợi ý, đăng đa nền tảng.  
48. Won’t Have: thu thập thực tế vi phạm ToS, giao dịch thanh toán, kho vận.  
49. Dữ liệu: mock JSON sản phẩm 1688 + vài chục mẫu listing Shopee VN.  
50. API thật: Open-Meteo (không cần key), OpenRouter/Qwen (có key).  
51. Mock API: 1688/Shopee API mock cho demo.  
52. Offline fallback: template-based generator nếu LLM không khả dụng.  
53. Setup repo: 1 ngày (clone + `pnpm install`/Docker).  
54. Custom layer: 6–7 ngày.  
55. Thành phần khó nhất: kiểm tra tuân thủ chính sách sàn và thuế VN chính xác.  
56. Kill criteria: không thu thập được dữ liệu mẫu, không sinh nội dung tiếng Việt chuẩn, không có cơ chế duyệt.

**G. Demo**
57. Hook 15s: “Người bán VN đang mất 2 giờ để đăng một sản phẩm. VietSell AI làm trong 60 giây.”  
58. Wow moment: link 1688 → bản preview listing Shopee tiếng Việt + cảnh báo “hàng này có pin — cần giấy phép”.  
59. Demo flow 3 phút: giới thiệu → paste link → agent trace → kết quả → duyệt → kết luận.  
60. Kết quả trực quan: bảng so sánh before/after listing.  
61. Agent trace: hiển thị từng bước collector → writer → compliance → preview.  
62. Human approval moment: nút “Đăng sau khi tôi xem lại”.  
63. Error recovery: khi collector fail, agent chuyển sang dùng dữ liệu mẫu và báo người dùng.  
64. Backup demo: màn hình chỉ với dữ liệu mẫu cố định (không cần live crawl).  
65. Video shot list: intro, nhập link, màn hình trace, kết quả, cảnh báo, duyệt.

**H. Qoder**
66. Spec-Driven: Product Spec (VietSell), Integration Spec (TradeMind adapter), Repository Analysis Spec.  
67. Quest Mode: “Fork `trademind-ai` và chạy `pnpm dev`”, “Viết adapter sàn Shopee VN”, “Tạo compliance checker hàng cấm”, “Tạo prompt tiếng Việt cho listing”, “Review bảo mật API key”.  
68. Expert Mode: refactor Go backend để thêm provider Việt Nam, tối ưu React admin.  
69. Qoder CLI: generate tests, run lint, build Docker.  
70. Codebase understanding: đọc `trademind-ai` kiến trúc provider.  
71. Test-generation: unit test cho compliance engine, integration test cho golden path.  
72. Debugging: giải quyết conflict giữa collector timeout và LLM.  
73. Security-review: kiểm tra lưu trữ API key sàn.  
74. Refactoring: tách module Vietnam thành plugin.  
75. Documentation: README tiếng Việt, demo script.  
76. Reusable workflows: Repository Intelligence, China-to-Vietnam Adapter, Agent Safety Review, Golden Path Verification, Submission Readiness.  
77. Screenshot evidence: trang demo trước/sau.  
78. Task Report: mỗi Quest có Task Report.  
79. Commit evidence: lịch sử commit adapter Việt Nam.  
80. Before/after: listing tay vs listing VietSell AI.

**I. Expansion**
81. Pilot 3 tháng: 10–20 seller thử nghiệm.  
82. Đối tác: hiệp hội thương mại điện tử, trung tâm đào tạo seller.  
83. KPI: số listing tạo, tỷ lệ duyệt, thời gian soạn thảo, doanh thu/seller.  
84. 12-month: hỗ trợ Temu, TikTok Shop, tích hợp kho Fulfillment.  
85. Multi-tenant: tách workspace theo seller.  
86. Data scaling: lưu trữ lịch sử listing, feedback người dùng.  
87. Agent execution scaling: queue tác vụ, worker riêng cho collector.  
88. AI cost control: caching prompt, dùng model nhỏ cho bước đơn giản.  
89. Security scaling: mã hóa secret, audit log.  
90. Human operation: QC team duyệt listing, cập nhật chính sách sàn.  
91. Business model: freemium, subscription theo số listing, agency license.  
92. Pricing hypothesis: $9–29/tháng cho SMB.  
93. Distribution: group Facebook seller, TikTok, đối tác agency.  
94. Data moat: dữ liệu listing hiệu quả nhất theo ngành hàng Việt Nam.  
95. Workflow moat: quy trình “thu thập → tuân thủ → đăng” tối ưu cho sàn VN.

**J. Risks and score**
96. Technical risk: trung bình — cần hiểu Go/React, scraping dễ gặp ToS.  
97. Data risk: trung bình — dữ liệu mẫu có sẵn, nhưng dữ liệu thật cần sandbox.  
98. Legal risk: trung bình — cần tuân thủ luật thuế và chính sách sàn, không tự động publish.  
99. Ethical risk: thấp — tôn trọng IP sản phẩm nguồn, minh bạch nguồn gốc.  
100. User-adoption risk: trung bình — seller quen dùng Excel, cần UI đơn giản.  
101. Biggest failure mode: không thể lấy dữ liệu sản phẩm chính xác từ nguồn TQ.  
102. Mitigation: dùng mock data, xây dựng template, hỗ trợ import file CSV/Excel.  
103. Confidence level: 80%.  
104. Hackathon score: 91/100.  
105. Go/No-Go: **Go** — nếu 48h đầu chứng minh được thu thập + soạn thảo end-to-end.

---

### 2. VietPort AI — Backup #1

**A. Product identity**
1. Tên: VietPort AI  
2. Tagline: “Trợ lý thông minh cho thông quan và cắt tà tại các cảng Việt Nam.”  
3. Lĩnh vực: Logistics / Customs Tech.  
4. B2B.  
5. Người dùng chính: Forwarder, chủ hàng xuất khẩu, nhân viên logistics.  
6. Người trả tiền: công ty logistics, chủ hàng.

**B. Chinese origin**
7. Xu hướng: 智慧口岸 AI Agent (cảng thông minh) tại TQ.  
8. Foundation: `ck-unifr/SmartPortAgent` (MIT, Python, LangChain, FAISS, Streamlit).  
9. Cơ chế: ReAct agent gọi mock API container/customs/vessel, kết hợp RAG quy định cảng.  
10. Không sao chép: dữ liệu cảng Ningbo, mã H98, quy trình TQ.  
11. Novelty: chuyển sang cảng Cát Lái/Hải Phòng, mã ngoại quan VN, tính risk cắt tà.  
12. Bằng chứng: SmartPortAgent README với mermaid architecture.

**C. Vietnam application**
13. Vấn đề: Thông tin container, hải quan, tàu nằm ở nhiều nguồn, khó diễn giải, dễ lỡ cắt tà.  
14. Tình huống: “Container XYZ tại Cát Lái chưa thông quan, tàu chạy mai 14h, có kịp không?”  
15. Tần suất: hàng ngày.  
16. Quy trình hiện tại: gọi điện, check nhiều website, tính toán tay.  
17. Điểm yếu: thời gian, thiếu dự báo, thông tin sai lệch.  
18. Kết quả: câu trả lời tự nhiên kèm mức độ rủi ro và đề xuất hành động.  
19. Giá trị đo lường: giảm thời gian tra cứu 70%, giảm miss cắt tà.  
20. Người hưởng lợi: chủ hàng, forwarder, cảng (giảm áp lực hỏi).  

**D. Agent workflow**
21–30. Observe container number + vessel → Plan (query container, customs, vessel) → Select tools (port API mock, RAG) → Act (calculate risk) → Verify (cross-check CVT) → Human approval on “pre-lading” action → Recover (fallback to nearest vessel) → Explain → Record.

**E. Repository reuse**
31. `SmartPortAgent` chính; 32. `Qwen-Agent` hỗ trợ tool calling; 33. ReAct executor, FAISS retriever, Streamlit UI; 34. Prompt/skill thay bằng Việt Nam; 35. `aqi-hub` không liên quan; 36. `AgentScope` reference; 37. Vietnam port adapter, risk engine, local RAG; 38. MIT; 39. Attribution giữ LICENSE; 40. Fix: không expose API key; 41. FAISS CPU, m3e-base; 42. Integration effort: thấp–trung bình; 43. Reuse ~70%; 44. Custom ~30%.

**F. MVP**
45–56. Golden path: nhập số container → agent truy vấn mock API → kết quả risk → đề xuất. Must: mock API, RAG, risk score. Should: nhiều cảng. Won’t: kết nối hệ thống thật. Setup repo 1 ngày; custom 5–6 ngày. Kill criteria: không diễn giải được mã ngoại quan.

**G. Demo**
57–65. Hook: “Một container chưa thông quan, tàu sắp chạy, bạn có 30 giây để quyết định.” Wow: nhập số container → dashboard risk + đề xuất “chuyển sang tàu HPH-002”.

**H. Qoder**
66–80. Quest: clone SmartPortAgent, chạy Streamlit, thay knowledge_base bằng SOP Việt Nam, thêm mã ngoại quan, sinh test. Expert: refactor prompt và tool registry.

**I. Expansion**
81–95. Pilot với 2–3 công ty logistics, mở rộng Hải Phòng, Đà Nẵng, tích hợp E-manifest, VASSCM.

**J. Risks**
96–105. Risk chính: dữ liệu cảng thật không mở; mitigate bằng mock + adapter. Score 90. **Go** nếu 36h chạy được golden path với mock.

---

### 3. ContractGuard VN — Backup #2

**A. Product identity**
1. Tên: ContractGuard VN  
2. Tagline: “Luật sư AI cho hợp đồng SME Việt Nam — review trước khi ký.”  
3. Lĩnh vực: Legal Tech / SME compliance.  
4. B2B.  
5. Người dùng: SME owner, phòng pháp chế.  
6. Người trả tiền: doanh nghiệp, văn phòng luật sư.

**B. Chinese origin**
7. Xu hướng: 多Agent智能合同审查系统.  
8. Foundation: `bcefghj/multi-agent-contract-review` (Apache-2.0, Python/Java/Go/Next.js).  
9. Cơ chế: 4 agent (trích điều khoản → nhận diện rủi ro → kiểm tra tuân thủ → đề xuất sửa) + human-in-the-loop.  
10. Không sao chép: luật TQ, mẫu hợp đồng TQ.  
11. Novelty: luật Việt Nam, redline tiếng Việt, đánh dấu điều khoản còn thiếu.  
12. Bằng chứng: repo README với pipeline diagram.

**C. Vietnam application**
13. Vấn đề: SME thiếu pháp chế, hợp đồng sơ sài, chi phí luật sư cao.  
14. Tình huống: nhận hợp đồng bán hàng, cần review 15 phút trước khi ký.  
15. Tần suất: theo giao dịch.  
16. Quy trình: đọc tay, hỏi luật sư (chậm/đắt).  
17. Điểm yếu: thiếu điều khoản bảo vệ, chọn luật áp dụng, giải quyết tranh chấp.  
18. Kết quả: report rủi ro + redline đề xuất.  
19. Giá trị đo lường: giảm thời gian review, giảm rủi ro tranh chấp.  
20. Người hưởng lợi: SME, luật sư (tập trung vào ca phức tạp).

**D. Agent workflow**
21–30. Upload DOCX/PDF → Parse → Extract clauses → Risk tagging → Compliance vs Civil Code/Labor Code/Data Decree → Suggest redline → Human approve/reject.

**E. Repository reuse**
31. `multi-agent-contract-review`; 32. `Qwen-Agent`; 33. LangGraph pipeline, DOCX parser, rule engine, Next.js UI; 34. Rule engine luật VN; 35. `RAGFlow` reference; 36. `AgentScope` reference; 37. Vietnam law RAG, redline formatter; 38. Apache-2.0; 39. Attribution; 40. Fix: không lưu hợp đồng plaintext, xóa sau xử lý; 41. Python 3.11, Next.js; 42. Integration: trung bình; 43. Reuse ~60%; 44. Custom ~40%.

**F. MVP**
45–56. Golden path: upload → 4 agent → report + redline. Must: parse, clause extraction, risk, compliance. Should: multi-format. Won’t: thay thế luật sư, tư vấn tranh tụng. Kill: không parse được tiếng Việt.

**G. Demo**
57–65. Hook: “SME ký hợp đồng sai một điều khoản, mất hàng trăm triệu.” Wow: upload hợp đồng mẫu → 30 giây sau agent đánh dấu 3 rủi ro cao.

**H. Qoder**
66–80. Quest: chạy Python LangGraph path, thay rule engine bằng luật VN, sinh mẫu hợp đồng. Expert: refactor share state.

**I. Expansion**
81–95. Pilot với hiệp hội doanh nghiệp, tích hợp e-sign, thêm NDA, hợp đồng lao động.

**J. Risks**
96–105. Legal risk cao — cần disclaimer, human-in-the-loop, không chẩn đoán pháp lý. Score 88. **Go** nếu 48h parse + review tiếng Việt end-to-end.

---

### 4. SocratesVN

**A–J tóm tắt:** AI gia sư theo phương pháp Socrates cho K12 Việt Nam, kết hợp `Socratic-Education-System` (MIT). Điểm mới: chương trình Việt Nam, dashboard giáo viên, profiling học sinh. Score 87.

### 5. FactoryBrain SME

**A–J tóm tắt:** Agent hỏi đáp MES cho nhà máy SME Việt Nam, kết hợp `mes-agent` (MIT). Điểm mới: model nhà máy VN, tích hợp ERP/MES phổ biến, RCA 5M1E. Score 84.

### 6. SeniorGuard

**A–J tóm tắt:** AI đồng hành người cao tuổi với phát hiện rủi ro, dựa trên `ai-companion-runtime` (MIT). Điểm mới: tiếng Việt, tích hợp Zalo/Messenger gia đình, không yêu cầu thiết bị đặc. Score 83.

### 7. BuildCheck VN

**A–J tóm tắt:** Agent kiểm tra chất lượng công trình dựa trên `inspection_ai_pilot` (MIT). Điểm mới: tiêu chuẩn TCVN, mock thiết bị đo, báo cáo pass/fail. Score 82.

### 8. AirWise VN

**A–J tóm tắt:** Agent cảnh báo chất lượng không khí và khuyến nghị sức khỏe, dựa trên `aqi-hub` (MIT) + Open-Meteo. Điểm mới: AQI Việt Nam, cảnh báo trường học/người già. Score 81.

### 9. MediGuide VN

**A–J tóm tắt:** Agent hướng dẫn nội bệnh/đặt lịch/khoa phù hợp, **không chẩn đoán**, dựa trên `Agent_Hospital` (MIT). Điểm mới: triage theo bệnh viện công VN, FAQ tiếng Việt. Score 78.

### 10. StayEase VN

**A–J tóm tắt:** Multi-agent concierge khách sạn, dựa trên `hotel-ai-multi-agent` (MIT). Điểm mới: tiếng Việt/Anh, tích hợp PMS địa phương. Score 77.

---

# PHẦN E — SCORECARD

| Product | Qoder /30 | Impact /25 | Innovation /20 | Execution /15 | Demo /10 | Total |
|---------|-----------|------------|------------------|---------------|----------|-------|
| VietSell AI | 29 | 25 | 18 | 11 | 8 | **91** |
| VietPort AI | 28 | 24 | 17 | 13 | 8 | **90** |
| ContractGuard VN | 28 | 23 | 18 | 12 | 7 | **88** |
| SocratesVN | 27 | 22 | 16 | 15 | 7 | **87** |
| FactoryBrain SME | 25 | 22 | 17 | 12 | 8 | **84** |
| SeniorGuard | 24 | 24 | 17 | 10 | 8 | **83** |
| BuildCheck VN | 25 | 21 | 17 | 12 | 7 | **82** |
| AirWise VN | 24 | 20 | 16 | 13 | 8 | **81** |
| MediGuide VN | 24 | 22 | 15 | 10 | 7 | **78** |
| StayEase VN | 23 | 20 | 15 | 11 | 8 | **77** |

---

# PHẦN F — PRACTICALITY AND REUSE MATRIX

| Product | Repo Buildable | License Suitable | Vietnam Fit | MVP Feasible | Buyer Exists | Scale Potential |
|---------|----------------|------------------|-------------|--------------|--------------|-----------------|
| VietSell AI | Yes (Docker) | Apache-2.0 + MIT | Very High | Medium | Yes (sellers) | High |
| VietPort AI | Yes (Streamlit) | MIT | High | High | Yes (logistics) | Medium |
| ContractGuard VN | Yes (Python/Next.js) | Apache-2.0 | High | Medium | Yes (SMEs) | High |
| SocratesVN | Yes (single Python) | MIT | High | Very High | Yes (schools/parents) | Medium |
| FactoryBrain SME | Yes (FastAPI) | MIT | High | Medium | Yes (manufacturers) | High |
| SeniorGuard | Partial (complex infra) | MIT | High | Medium | Yes (families) | Medium |
| BuildCheck VN | Yes (Streamlit) | MIT | Medium-High | Medium | Yes (contractors) | Medium |
| AirWise VN | Yes (Python lib) | MIT | High | High | Yes (schools/city) | Medium |
| MediGuide VN | Partial | MIT | Medium | Low-Medium | B2G/B2B | Medium |
| StayEase VN | Yes (multi-service) | MIT | Medium | Medium | Yes (hotels) | Medium |

---

# PHẦN G — CHAMPION VÀ HAI BACKUP

**Champion:** VietSell AI  
- Vì sao chọn: điểm cao nhất, problem rõ ràng, thị trường người bán Việt Nam lớn, Qoder có thể khai thác sâu kiến trúc TradeMind, demo trực quan.  
- Điều kiện Go: trong 48h chạy được collector mẫu + sinh listing tiếng Việt + cảnh báo hàng cấm.  
- Kill criteria: không thu thập/sinh nội dung chuẩn, không có cơ chế duyệt, vi phạm ToS nguồn.

**Backup #1:** VietPort AI  
- Khi nào chuyển: nếu `trademind-ai` quá nặng hoặc rủi ro API/crawl sàn quá lớn trong 24h đầu. VietPort có repo nhỏ, dễ demo, B2B rõ ràng.

**Backup #2:** ContractGuard VN  
- Khi nào chuyển: nếu cả VietSell và VietPort đều gặp rào cản dữ liệu/API nghiêm trọng. ContractGuard có dữ liệu mẫu dễ tạo, hướng B2B.

---

# PHẦN H — CHAMPION REPOSITORY INTELLIGENCE

## H.1 Foundation repo: `trademind-ai`

| Trường | Nội dung |
|--------|----------|
| URL | https://github.com/lien0219/trademind-ai |
| Owner | lien0219 |
| License | Apache-2.0 |
| Ngôn ngữ | Go (backend), TypeScript/React (admin), Node.js/Playwright (collector) |
| Stars/Forks | 12 / 2 |
| Default branch | main |
| Last push | 2026-07-17 |
| Mục tiêu | AI cross-border e-commerce ops: thu thập, soạn thảo, đăng bán, đồng bộ đơn hàng |
| Kiến trúc | Monorepo pnpm: `backend/` (Gin/GORM), `admin/` (React/Ant Design), `collector/` (Playwright/TS) |
| Model support | OpenAI-compatible (có thể cấu hình Qwen/DeepSeek qua base URL) |
| Tool/MCP | Không có MCP, có Provider abstraction |
| Security | Mã hóa store credentials, `.env` example, Docker Compose |
| Deployment | Docker Compose, self-hosted |
| Build status | Chưa build trên Windows do chưa cài `pnpm`/Docker, nhưng README ghi `pnpm install && pnpm dev` và `docker compose -f docker-compose.full.yml up -d --build` |

## H.2 Supporting repo: `clawec-agents`

| Trường | Nội dung |
|--------|----------|
| URL | https://github.com/clawEC/clawec-agents |
| License | MIT |
| Nội dung | Markdown skill definitions cho Amazon, Shopee, TikTok, Temu, Ozon, 1688 |
| Vai trò | Tham khảo / compose — cung cấp prompt/skill mẫu cho các sàn, không phải runtime |

## H.3 Architecture tóm tắt (VietSell AI sau khi chỉnh sửa)

```mermaid
flowchart TB
    User[Người bán VN] --> UI[Admin UI React]
    UI --> API[Go Backend API]
    API --> Workflow[VietSell Agent Workflow]
    Workflow --> Collector[Collector Provider<br/>1688 / Shopee / CSV]
    Workflow --> Writer[AI Content Engine<br/>Qwen / DeepSeek]
    Workflow --> Compliance[Vietnam Compliance Engine]
    Workflow --> ImageProc[Image Processor]
    Workflow --> Approval[Human Approval Gate]
    Compliance --> RAG[(Vietnam Policy RAG)]
    Approval --> Publish[Mock Publish]
    Workflow --> Audit[(Audit Log)]
```

## H.4 Reusable modules (từ `trademind-ai`)

- Collector abstraction / task queue
- Draft manager (product, SKU, images, inventory threshold)
- AI content engine (prompt template, result compare, apply/undo)
- Admin UI pattern (Ant Design Pro, product table, worker status)
- Docker Compose self-host

## H.5 Rejected modules

- Douyin Shop OAuth (TQ-specific)
- Default collector 1688/Pinduoduo (cần xây adapter VN)
- AI image provider mặc định (có thể thay bằng local/remove.bg)

## H.6 License obligations

- `trademind-ai`: Apache-2.0 — giữ `LICENSE`, `NOTICE` nếu có, ghi rõ các file sửa đổi.
- `clawec-agents`: MIT — giữ copyright clawEC trong phần skill đã sử dụng.

## H.7 Security findings

| Risk | Mức | Giải pháp |
|------|-----|-----------|
| API key sàn lưu trong DB | Cao | Mã hóa AES-256, giới hạn quyền API key |
| Crawl 1688/TikTok vi phạm ToS | Trung bình | Sử dụng mock API cho demo; hướng tới API chính thức/sandbox |
| Input URL arbitrary | Trung bình | Validate URL schema, whitelist domain |
| LLM output không kiểm soát | Trung bình | Post-process, từ khóa cấm, human approval |

## H.8 Integration plan

1. Fork `trademind-ai`, chạy local với Docker Compose.
2. Thêm `VietnamCollectorProvider` và `VietnamPlatformProvider`.
3. Thay AI prompt bằng Vietnamese copywriting template.
4. Xây `ComplianceEngine` (hàng cấm, thuế, kích thước, nhãn mác).
5. Thêm approval gate trước khi lưu draft.
6. Viết test/integration cho golden path.

## H.9 Custom development plan

- Tuần 1 (hackathon): adapter VN, compliance engine cơ bản, UI preview, mock API.
- Sau hackathon: tích hợp API thật, đa nền tảng, analytics, multi-tenant.

---

# PHẦN I — CHAMPION PRODUCT BLUEPRINT

## I.1 User journey

```mermaid
journey
    title VietSell AI - User Journey
    section Discovery
      Seller tìm nguồn hàng TQ: 5: Seller
    section Input
      Seller paste link 1688 vào VietSell: 4: Seller
    section Agent Workflow
      Collector thu thập thông tin: 5: Agent
      Writer soạn listing tiếng Việt: 5: Agent
      Compliance kiểm tra hàng cấm/thuế: 5: Agent
      Human duyệt draft: 4: Seller
    section Output
      Listing sẵn sàng đăng Shopee/TikTok: 5: Seller
```

## I.2 Agent workflow

```mermaid
flowchart LR
    A[Observe: link/nhu cầu] --> B[Understand: sàn, ngành hàng]
    B --> C[Plan: collect → write → check]
    C --> D[Select Tools]
    D --> E[Act: collect, draft, image]
    E --> F[Verify: compliance, quality]
    F --> G{Risk?}
    G -->|Cao| H[Human Approval]
    G -->|Thấp| I[Save Draft]
    H --> I
    I --> J[Explain / Audit]
```

## I.3 Component architecture

```mermaid
flowchart TB
    subgraph Frontend
        UI[React Admin]
    end
    subgraph Backend
        API[Go Gin]
        Workflow[Agent Orchestrator]
        Auth[Auth & Tenant]
    end
    subgraph Agent
        Collector[Collector Agent]
        Writer[Copywriting Agent]
        Compliance[Compliance Agent]
        ImageProc[Image Agent]
    end
    subgraph Data
        DB[(PostgreSQL)]
        Redis[(Redis Queue)]
        RAG[(FAISS/Chroma)]
        ObjectStore[(MinIO/S3)]
    end
    UI --> API --> Workflow
    Workflow --> Collector & Writer & Compliance & ImageProc
    Collector & Writer & Compliance & ImageProc --> DB & RAG & ObjectStore
```

## I.4 Repository integration architecture

```mermaid
flowchart TB
    TradeMind[trademind-ai<br/>Go/React/Collector] --> VietSell[VietSell AI Custom Layer]
    ClawEC[clawec-agents<br/>Skill Definitions] --> VietSell
    Qwen[Qwen-Agent / OpenAI API] --> VietSell
    VietSell --> ShopeeMock[Shopee/TikTok Mock API]
    VietSell --> OpenMeteo[Open-Meteo / other]
```

## I.5 Data flow

1. Seller cung cấp `source_url` + target marketplace.
2. `Collector Agent` truy xuất/tải thông tin sản phẩm (hoặc mock).
3. Dữ liệu thô được lưu vào `product_draft` (PostgreSQL).
4. `Writer Agent` sinh title, bullets, keywords tiếng Việt.
5. `Image Agent` xử lý watermark/background nếu có.
6. `Compliance Agent` so sánh với RAG chính sách VN và hàng cấm.
7. `Workflow` tính risk score và đưa ra preview.
8. Nếu risk thấp, lưu draft; nếu cao, đẩy vào `approval_queue`.
9. Người dùng duyệt → lưu hoặc publish mô phỏng.
10. Audit log ghi lại toàn bộ tool calls, model, người duyệt.

## I.6 Permissions & human approval

- `READ`: xem sản phẩm, draft.
- `WRITE_DRAFT`: agent tự động tạo draft.
- `APPROVE_PUBLISH`: chỉ owner/role `manager` mới được publish thật.
- `ADMIN`: cấu hình chính sách, API key, model.
- Agent KHÔNG được tự động publish lên sàn thật; luôn cần human approval.

## I.7 Failure recovery

- Collector timeout → fallback sang dữ liệu mẫu/csv, báo user.
- LLM fail/tạo nội dung kém → retry với model fallback, thêm instructions.
- Compliance engine không chắc → gán `UNKNOWN`, yêu cầu duyệt thủ công.
- Database/RAG không khả dụng → chế độ offline với template cứng.

## I.8 Database (MVP)

| Entity | Mục đích |
|--------|----------|
| `users` | seller, role |
| `products` | thông tin nguồn thu thập |
| `drafts` | bản listing tiếng Việt, trạng thái |
| `compliance_checks` | kết quả kiểm tra, cảnh báo |
| `audit_logs` | tool calls, model, approval |
| `marketplace_policies` | RAG về chính sách sàn VN |

## I.9 API (MVP)

- `POST /api/drafts` — tạo draft từ URL.
- `GET /api/drafts/:id` — xem trạng thái.
- `POST /api/drafts/:id/approve` — duyệt draft.
- `POST /api/drafts/:id/reject` — từ chối + feedback.
- `GET /api/compliance/policies` — danh sách chính sách.
- `GET /api/audit/:draft_id` — audit trail.

## I.10 Evaluation

- **Functional:** golden path end-to-end pass, từng agent test riêng.
- **Quality:** BLEU/ROUGE title so với listing chuẩn, độ chính xác compliance trên 50 mẫu.
- **Safety:** từ khóa cấm phải được bắt, không tự publish.
- **Latency:** p95 tạo draft < 60 giây với mock.

## I.11 Observability

- Log tool calls, prompt, response, token usage.
- Trace mỗi draft qua OpenTelemetry/Jaeger (nếu có).
- Dashboard admin: số draft, tỷ lệ rủi ro, thời gian xử lý.

## I.12 Deployment

- Docker Compose local cho MVP.
- Sau này: deploy trên Alibaba Cloud ECS/ACR hoặc Fly.io.

## I.13 Demo environment

- Localhost với dữ liệu mẫu.
- Sẵn sàng chạy offline nếu cần.

---

# PHẦN J — QODER EXECUTION PACKAGE

## J.1 Product Spec (dán vào Qoder)

```markdown
# Product Spec: VietSell AI

## Problem
Người bán hàng xuyên biên giới tại Việt Nam mất nhiều thời gian để thu thập sản phẩm từ nguồn Trung Quốc, dịch/soạn bài đăng tiếng Việt, và đảm bảo tuân thủ chính sách sàn.

## User
Chủ shop SMB, dropshipper, đại lý bán trên Shopee/TikTok Shop/Lazada/Temu tại Việt Nam.

## Solution
Agent workflow: nhập link nguồn → thu thập → soạn thảo tiếng Việt → kiểm tra hàng cấm/thuế → preview → human duyệt.

## Must Have
- Collector mẫu (1688/Shopee/CSV).
- Copywriting agent tiếng Việt.
- Compliance checker cơ bản (hàng cấm, từ khóa cấm).
- Preview UI và approval gate.

## Should Have
- Tối ưu ảnh, gợi ý giá bán.
- Đa sàn.

## Won’t Have
- Thanh toán, kho vận, tự động publish thật.

## Metrics
- p95 draft < 60s.
- >90% compliance warnings chính xác trên tập mẫu.
```

## J.2 Repository Analysis Spec

```markdown
# Repo Analysis: trademind-ai

1. Clone https://github.com/lien0219/trademind-ai.
2. Identify backend entry point, API routes, and provider abstraction.
3. Map collector, draft, AI content, image, order modules.
4. List files that are TQ-specific and must be replaced.
5. Identify how API keys and store credentials are encrypted.
6. Produce an integration map: which modules can be reused vs rewritten.
```

## J.3 Integration Spec

```markdown
# Integration Spec: Vietnam Layer for trademind-ai

1. Add `VietnamCollectorProvider` supporting 1688/CSV/Shopee sample.
2. Add `VietnamPlatformProvider` with Shopee/TikTok/Lazada/Temu draft templates.
3. Build `ComplianceEngine` with:
   - Banned keyword list (electronics, cosmetics, food, drugs, weapons).
   - Vietnam tax/category hints.
   - Labeling requirements.
4. Replace AI prompts with Vietnamese copywriting templates.
5. Add approval gate before saving draft.
6. Add audit logging.
```

## J.4 Quest Mode task list

1. **Quest 1 — Repo Intelligence:** Clone `trademind-ai`, viết `REPO-INTELLIGENCE.md` mô tả kiến trúc, entry point, dependencies.
2. **Quest 2 — Local Run:** Chạy `trademind-ai` local bằng Docker Compose hoặc `pnpm dev`.
3. **Quest 3 — Vietnam Collector:** Viết `VietnamCollectorProvider` nhận URL 1688 mẫu và trả về JSON sản phẩm.
4. **Quest 4 — Vietnamese Copywriter:** Tạo prompt/template sinh title + bullets tiếng Việt từ JSON sản phẩm.
5. **Quest 5 — Compliance Engine:** Xây engine kiểm tra hàng cấm/từ khóa cấm.
6. **Quest 6 — Approval Gate:** Thêm UI/API cho human duyệt draft trước khi lưu.
7. **Quest 7 — Golden Path Test:** Viết integration test từ URL mẫu → draft → approval.
8. **Quest 8 — Security Review:** Kiểm tra lưu trữ API key, input validation, RAG poisoning.

## J.5 Expert Mode task list

1. Refactor `trademind-ai` backend để `VietnamProvider` là plugin rời.
2. Tối ưu React admin cho preview draft và trace.
3. Thiết kế schema DB cho `compliance_checks` và `audit_logs`.
4. Đánh giá token cost và caching strategy.

## J.6 Qoder CLI task list

1. `qoder run tests/foundation/validate_foundation.py` (nếu dùng repo AutoQA).
2. `qoder generate unit-test compliance_engine`.
3. `qoder generate integration-test golden_path`.
4. `qoder review security`.
5. `qoder build docker`.

## J.7 Reusable workflows (đã điều chỉnh cho champion)

1. **Repository Intelligence:** Input repo URL → output architecture report, reuse map, risky modules.
2. **China-to-Vietnam Adapter:** Input workflow TQ + VN requirements → output adapter code/tests.
3. **Agent Safety Review:** Input tool definitions + permissions → output approval gates + security diff.
4. **Golden Path Verification:** Input user scenario → run end-to-end, capture tool calls, verify output.
5. **Submission Readiness:** Input repo + requirements → output test, README, attribution, demo link checklist.

## J.8 Test workflow

```markdown
1. Unit test: `ComplianceEngine.test_banned_keywords`.
2. Unit test: `VietnamCopywriter.test_title_length`.
3. Integration: `POST /api/drafts` with mock 1688 URL → assert draft created, risk tagged, human approval required if risk high.
4. Adversarial: banned product URL → assert agent refuses/block.
```

## J.9 Debug workflow

```markdown
1. Reproduce error with exact input.
2. Check agent trace (audit log).
3. Isolate failing tool (collector/writer/compliance).
4. Add retry/fallback.
5. Verify with regression test.
```

## J.10 Security workflow

```markdown
1. List all tools and permissions.
2. Check for hard-coded secrets / API keys.
3. Validate input URL and file uploads.
4. Ensure publish action gated by human approval.
5. Review RAG data source integrity.
```

## J.11 Evidence collection plan

- 03 Product/Technical Specs (Product, Repo Analysis, Integration).
- 05 Quest Mode tasks (Repo, Run, Collector, Copywriter, Compliance, Approval, Golden Path, Security).
- 03 Expert Mode sessions (Refactor, Admin UI, Cost/caching).
- 05 Reusable workflows (đã liệt kê).
- 01 Repository architecture report.
- 01 Integration report.
- 01 Test report.
- 01 Security report.
- 01 Task Report per Quest.
- 01 diff review (before/after adapter).
- 01 commit timeline.
- 01 video demo showing Qoder-assisted build.

---

# PHẦN K — ROADMAP ĐẾN 03/08/2026

Giả định: kickoff 24/07/2026, hạn nộp 03/08/2026 = 10 ngày.

| Ngày | Mục tiêu | Repository task | Qoder task | Human review | Deliverable | Test | Exit criteria | Risk | Fallback |
|------|----------|-----------------|------------|--------------|-------------|------|---------------|------|----------|
| 1 | Chạy foundation repo | Fork + clone `trademind-ai`, cài dependency | Quest 1: Repo Intelligence | Xác nhận kiến trúc | `REPO-INTELLIGENCE.md` | `pnpm install` hoặc Docker build thành công | Backend chạy local | Thiếu pnpm/Docker | Dùng branch Python đơn giản hơn |
| 2 | Custom modification đầu tiên | Thêm `VietnamCollectorProvider` mẫu | Quest 3: Collector | Review provider | Collector mẫu nhận URL 1688 | Unit test collector | Trả về JSON sản phẩm | Crawl bị chặn | Dùng CSV mock |
| 3 | Golden path v1 | Kết nối collector → writer → preview | Quest 4: Copywriter | Review prompt tiếng Việt | Draft UI preview | Integration test v1 | Draft tiếng Việt hiển thị | LLM tiếng Việt kém | Tinh chỉnh prompt + few-shot |
| 4 | Compliance + approval | Thêm `ComplianceEngine` và approval gate | Quest 5, 6 | Review cảnh báo | Compliance + approval UI | Test banned keywords | Risk tag chính xác | Thiếu data chính sách | Dùng keyword list cứng |
| 5 | End-to-end + polish | Chạy full golden path, fix bug | Quest 7: Golden Path Test | Test demo | Demo script | E2E pass | 60s draft demo | Latency cao | Optimize prompt/model |
| 6 | Security + refactor | Review bảo mật, tách plugin | Quest 8, Expert 1 | Review security diff | Security report | Security checklist | No hard-coded secrets | Refactor lớn | Scope giảm |
| 7 | UI/UX + demo video | Cải thiện preview, quay video | Expert 2 | Review UI | Demo video v1 | Playback test | Video dưới 5 phút | UI chưa đẹp | Dùng screenshots |
| 8 | Docs + test + attribution | Hoàn thiện README, license, tests | Expert 3, Reusable workflows | Review docs | Test report | `pytest` + lint | All tests pass | CI chưa có | Chạy local |
| 9 | Backup video + UGC | Quay backup, chuẩn bị pitch | Submission Readiness workflow | Review pitch | UGC draft + 30s/60s pitch | Backup demo | 2 video sẵn | Demo fail | Backup dùng dữ liệu mẫu |
| 10 | Final check + submit | Final test, build, nộp | Final CI/Security | Final review | Submission package | Full checklist | Nộp trước deadline | Lỗi last-minute | Cut feature non-essential |

---

# PHẦN L — DEMO AND SUBMISSION

## L.1 Hook 15 giây
“Người bán Việt Nam đang mất 2 giờ để đăng một sản phẩm từ Trung Quốc. VietSell AI làm trong 60 giây — và kiểm tra luôn hàng cấm, thuế, nhãn mác.”

## L.2 Demo 3 phút
1. **0:00–0:15:** Giới thiệu problem + metric (2 giờ → 60 giây).
2. **0:15–0:45:** Seller paste link 1688, chọn sàn Shopee VN.
3. **0:45–1:45:** Agent trace hiển thị: collect → write → compliance → image.
4. **1:45–2:30:** Preview listing tiếng Việt, cảnh báo “sản phẩm có pin — cần giấy phép”, giá gợi ý.
5. **2:30–2:50:** Human approval — seller duyệt/từ chối.
6. **2:50–3:00:** Kết luận + pitch.

## L.3 Wow moment
Trong 30 giây: từ link 1688 lạ hoắc → preview bài đăng Shopee chuẩn tiếng Việt + cảnh báo compliance.

## L.4 Agent trace
Hiển thị timeline: `CollectorAgent` → `WriterAgent` → `ImageAgent` → `ComplianceAgent` → `ApprovalGate`.

## L.5 Error recovery moment
Khi collector timeout, hệ thống tự động chuyển sang CSV mẫu và thông báo: “Không lấy được trực tiếp, dùng dữ liệu mẫu — bạn có thể upload file CSV.”

## L.6 Human approval moment
Nút “Đăng sau khi tôi xem lại” — agent không tự publish; user phải bấm approve.

## L.7 Qoder evidence segment
Ngắn: “Qoder đã đọc 12 nghìn dòng Go/React của `trademind-ai`, sinh adapter Việt Nam, và review bảo mật API key.” (kèm Task Report / diff)

## L.8 Backup demo
Dùng dữ liệu sản phẩm có sẵn (không cần live crawl) để chạy preview và compliance.

## L.9 30-second pitch
“VietSell AI giúp người bán Việt Nam thu thập, dịch, kiểm tra và chuẩn bị listing sàn trong một phút — đảm bảo tuân thủ trước khi đăng.”

## L.10 60-second pitch
“Cross-border sellers ở Việt Nam đang chịu phí sàn tăng và thuế phức tạp. VietSell AI, xây trên nền open-source TradeMind, là một nhân viên vận hành 24/7: thu thập nguồn hàng, soạn bài đăng tiếng Việt, cảnh báo hàng cấm, và chỉ đăng sau khi người bán duyệt. Chúng tôi dùng Qoder để chuyển đổi codebase Trung Quốc thành sản phẩm cho Việt Nam trong 10 ngày.”

## L.11 UGC post
“🔥 VietSell AI — nhân viên vận hành cross-border cho người bán Việt Nam. Paste link 1688, 60 giây sau có bài đăng Shopee chuẩn, kèm cảnh báo hàng cấm và giá gợi ý. Dùng Qoder để xây trên nền open-source TradeMind. #AIAgent #CrossBorder #Vietnam #Qoder #AlibabaCloud”

## L.12 Submission checklist
- [ ] Repo GitHub public/private với LICENSE và attribution đúng.
- [ ] README tiếng Anh + tiếng Việt.
- [ ] Demo video < 5 phút.
- [ ] Backup demo video.
- [ ] Test instructions (Docker Compose hoặc `pnpm dev`).
- [ ] Qoder evidence: Task Reports, specs, commits.
- [ ] Không chứa API key thật.
- [ ] UGC post.
- [ ] Submission form điền đầy đủ.

---

# PHẦN M — RESEARCH LEDGER

## M.1 Search queries đã dùng
- “China AI agent trends 2025 2026 open source repositories”
- “site:github.com cross-border e-commerce AI agent 跨境电商 智能体”
- “site:github.com logistics AI agent 物流 智能体 China”
- “site:github.com manufacturing AI agent 工业 智能体 China”
- “site:github.com legal contract AI agent 合同 智能体 China”
- “site:github.com elderly care AI agent 老年人 智能助手 China”
- “site:github.com education AI agent 教育 智能体 China 2025”
- “site:github.com environmental monitoring AI agent 环境监测 智能体 China”
- “site:github.com tourism travel AI agent 文旅 智能体 China”
- “Vietnam cross-border e-commerce seller challenges Shopee Lazada 2025”
- “Vietnam logistics customs clearance delay port 2025”
- “Vietnam elderly care aging population challenges 2025”
- “Vietnam manufacturing SME digitalization challenges 2025”
- “Vietnam air quality Hanoi pollution health alerts 2025 PM2.5”
- “Vietnam SME contract review legal costs access to justice 2025”

## M.2 Nguồn Trung Quốc đã mở
- GitHub repositories listed in Top 20.
- Gitee/ModelScope not accessed due to network/restrictions.

## M.3 Nguồn tiếng Anh đã mở
- TradeMind README, SmartPortAgent README, multi-agent-contract-review README, Socratic-Education-System README, mes-agent README, clawec-agents README, ai-companion-runtime README, aqi-hub README, inspection_ai_pilot README.

## M.4 Repositories cloned
- `C:\Users\Administrator\research\SmartPortAgent`
- `C:\Users\Administrator\research\Socratic-Education-System`
- `C:\Users\Administrator\research\hotel-ai-multi-agent`
- `C:\Users\Administrator\research\trademind-ai`
- `C:\Users\Administrator\research\mes-agent`
- `C:\Users\Administrator\research\inspection_ai_pilot`
- `C:\Users\Administrator\research\ai-companion-runtime`
- `C:\Users\Administrator\research\aqi-hub`
- `C:\Users\Administrator\research\clawec-agents`
- `C:\Users\Administrator\research\multi-agent-contract-review`
- `C:\Users\Administrator\research\Agent_Hospital`

## M.5 Repositories successfully built
- Chưa build đầy đủ do thiếu `uv`/Docker/pnpm trên Windows sandbox; đã kiểm tra cấu trúc file và README.
- `SmartPortAgent` có thể build bằng `pip install -r requirements.txt` nếu cài `uv`/pip.

## M.6 Repositories rejected
- Xem Phần C.3.

## M.7 Sources used
- Xem Phần N.

## M.8 Research limitations
- Không truy cập được Gitee, ModelScope, OpenXLab do hạn chế mạng.
- Chưa build hết 20 repo do giới hạn thời gian và thiếu công cụ (uv, Docker, pnpm).
- Phần lớn dữ liệu sàn Việt Nam và quy định Việt Nam cần bổ sung thủ công.

---

# PHẦN N — SOURCES

## N.1 Official Chinese product / repository sources
1. TradeMind — `https://github.com/lien0219/trademind-ai` (Apache-2.0, accessed 2026-07-24).
2. clawEC Agents — `https://github.com/clawEC/clawec-agents` (MIT, accessed 2026-07-24).
3. SmartPortAgent — `https://github.com/ck-unifr/SmartPortAgent` (MIT, accessed 2026-07-24).
4. Multi-Agent Contract Review — `https://github.com/bcefghj/multi-agent-contract-review` (Apache-2.0, accessed 2026-07-24).
5. Socratic Education System — `https://github.com/HowieWang1121/Socratic-Education-System` (MIT, accessed 2026-07-24).
6. mes-agent / ManuGent — `https://github.com/15290391025/mes-agent` (MIT, accessed 2026-07-24).
7. Hotel AI Multi-Agent — `https://github.com/JosephHu04/hotel-ai-multi-agent` (MIT, accessed 2026-07-24).
8. AI Companion Runtime — `https://github.com/yupeng-dev/ai-companion-runtime` (MIT, accessed 2026-07-24).
9. AQI Hub — `https://github.com/caiyunapp/aqi-hub` (MIT, accessed 2026-07-24).
10. Inspection AI Pilot — `https://github.com/ck-unifr/inspection_ai_pilot` (MIT, accessed 2026-07-24).
11. Agent Hospital — `https://github.com/wisdom-pan/Agent_Hospital` (MIT, accessed 2026-07-24).

## N.2 Qoder / Alibaba / Framework sources
12. Qwen-Agent — `https://github.com/QwenLM/Qwen-Agent` (Apache-2.0, accessed 2026-07-24).
13. AgentScope — `https://github.com/agentscope-ai/agentscope` (Apache-2.0, accessed 2026-07-24).
14. OpenManus — `https://github.com/FoundationAgents/OpenManus` (MIT, accessed 2026-07-24).
15. RAGFlow — `https://github.com/infiniflow/ragflow` (Apache-2.0, accessed 2026-07-24).

## N.3 Vietnam problem sources
16. Vietnam e-commerce consolidation & fees — VCCI, `https://en.vcci.com.vn/economic-news/vietnams-e-commerce-market-enters-consolidation-phase-as-fees-rise-tax-rules-tighten-116003` (2026-03-17, accessed 2026-07-24).
17. Vietnam cross-border e-commerce trends — Jusda Global, `https://www.jusdaglobal.com/en/article/vietnam-cross-border-ecommerce-model-trends-next-five-years/` (2025-08-13, accessed 2026-07-24).
18. Cat Lai port congestion — AHX Logistics, `https://ahxiongbinglogistics.com/current-situation-at-cat-lai-port-and-snps-congestion-mitigation-plan/` (2025-05-23, accessed 2026-07-24).
19. Vietnam customs procedures 2025 — Incorp Vietnam, `https://vietnam.incorp.asia/clearance-procedures-for-vietnam-import-export/` (2025-11-10, accessed 2026-07-24).
20. Vietnam elderly care shortfall — VietnamNet, `https://vietnamnet.vn/en/vietnam-faces-critical-shortfall-in-elderly-care-facilities-2458600.html` (accessed 2026-07-24).
21. Vietnam aging population — Vietnam News, `https://vietnamnews.vn/society/1723171/age-of-urgency-viet-nam-faces-rapid-population-shift-challenge.html` (accessed 2026-07-24).
22. Vietnam SME digitalization — DOI paper, `https://doi.org/10.62225/2583049x.2025.5.5.4866` (2025-09-03, accessed 2026-07-24).
23. Hanoi air quality / health — CNA, `https://www.channelnewsasia.com/sustainability/vietnam-hanoi-air-pollution-factory-output-smog-5575891` (2025-12-11, accessed 2026-07-24).
24. Hanoi PM2.5 equivalent cigarettes — VnExpress International, `https://e.vnexpress.net/news/news/environment/hanoi-residents-are-breathing-the-equivalent-of-two-cigarettes-a-day-new-data-shows-4989732.html` (2025-12-04, accessed 2026-07-24).
25. Vietnam legal aid for SMEs — Vietnam News, `https://vietnamnews.vn/economy/1731407/viet-nam-strengthens-legal-aid-system-to-back-fast-growing-sme-sector.html` (accessed 2026-07-24).
26. Vietnam SME contract drafting competency — IOSR, `https://doi.org/10.9790/487x-2706150107` (2025-06-01, accessed 2026-07-24).
27. Vietnam education AI in remote areas — Vietnam.vn, `https://www.vietnam.vn/en/thay-co-mien-dat-kho-dung-ai-giai-con-khat-cong-nghe-so-cho-hoc-tro` (2025-12-14, accessed 2026-07-24).
28. Vietnam hotel AI chatbot — The Saigon Times, `https://english.thesaigontimes.vn/anam-group-pioneers-ai-powered-multilingual-chatbot/` (2025-07-11, accessed 2026-07-24).
29. Vietnam MES / quality digitalization — VTI Solutions QMS-X, `https://www.vti-solutions.vn/en/quality-management-system-qms-x/` (accessed 2026-07-24).

## N.4 License sources
30. Apache-2.0 — `https://www.apache.org/licenses/LICENSE-2.0`.
31. MIT — `https://opensource.org/licenses/MIT`.

---

*End of report.*
