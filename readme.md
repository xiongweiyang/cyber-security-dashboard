| 周数     | 阶段目标                       | Python 后端（FastAPI）                                       | React 前端                                                 | 网络安全实践（TryHackMe 等）                              | 实践项目 / 任务                                   | 预期成果 / 检查点                              |
| -------- | ------------------------------ | ------------------------------------------------------------ | ---------------------------------------------------------- | --------------------------------------------------------- | ------------------------------------------------- | ---------------------------------------------- |
| **1**    | 环境 + FastAPI 入门 + 安全基础 | 安装 Python/FastAPI/Uvicorn；Pydantic 模型；基本路由、POST/GET | 复习 Vue 思维 → React 基础（Vite + TypeScript + Hooks）    | Pre Security / Introductory Networking（完成前半部分）    | 端口扫描 API（socket 版，如我上次给的代码）       | 后端能跑 /docs 接口；TryHackMe 完成 5-8 个房间 |
| **2**    | 数据库集成 + 简单前端          | SQLModel + PostgreSQL；CRUD 操作（存扫描结果）               | React 组件、状态管理（useState/useEffect）、Axios 调用后端 | Pre Security 继续 + Linux Fundamentals                    | 把端口扫描结果存入数据库；前端简单页面显示结果    | 数据库能存取数据；前端能调用 API 显示列表      |
| **3**    | 认证 + 扫描增强                | JWT 认证；依赖注入；错误处理                                 | 登录/注册页面 + Token 管理（React Router）                 | Web Fundamentals（OWASP Top 10 基础）                     | 添加用户认证到扫描 API                            | 带登录的安全扫描工具雏形                       |
| **4**    | 全栈连接 + UI 美化             | CORS、Middleware；更多安全端点（WHOIS、简单子域名枚举）      | TailwindCSS + 仪表盘布局（Chart.js 或 Recharts 显示数据）  | Jr Penetration Tester 入门房间                            | **里程碑项目**：基础安全仪表盘（扫描 + 历史记录） | 可交互的 Dashboard，能一键扫描并展示           |
| **5**    | 自动化脚本 + 实时              | asyncio + Celery（或简单后台任务）；日志解析                 | 实时更新（Polling 或 WebSocket 入门）                      | SOC Level 1 基础（日志分析）                              | 自动化日志分析工具（Python 脚本 + API）           | 能解析日志并在前端可视化                       |
| **6**    | 高级后端 + 图表                | FastAPI + SQLModel 优化；API 文档美化                        | 高级组件（表格、分页、过滤）；主题切换                     | Web Vulnerabilities（SQLi、XSS 等）                       | 集成更多扫描（如简单 Web 漏洞检查）               | 项目功能较完整，代码结构清晰                   |
| **7**    | Docker + 部署准备              | Dockerize 后端；环境变量管理                                 | Vite 构建优化                                              | TryHackMe Web Fundamentals 进阶                           | 把项目容器化                                      | 项目能在 Docker 中运行                         |
| **8**    | 前端完善 + 测试                | 添加更多安全 API（威胁情报模拟）                             | 完整 Dashboard（多页面、图表、导出报告）                   | 完成 Pre Security 全路径                                  | **中期里程碑**：全栈安全仪表盘 v1.0               | GitHub 仓库整洁，有 README 和截图              |
| **9-10** | 安全专项 + 项目迭代            | 集成开源工具（python-nmap、scapy 基础）；异常检测简单脚本    | 高级交互（暗黑模式、响应式、导出 PDF）                     | SOC Level 1 或 Jr Penetration Tester 继续                 | 增加“威胁地图”或“自动化报告”功能                  | 项目有明显安全特色                             |
| **11**   | 优化 + 文档                    | 单元测试（pytest）；性能优化                                 | 代码拆分、性能优化                                         | 复习 OWASP Top 10 + 做 1-2 个 CTF 房间                    | 完善项目文档、添加模拟数据                        | 项目可演示给别人看                             |
| **12**   | 作品集 + 求职准备              | 部署到 Render/Railway（免费）                                | 最终 UI 打磨                                               | 完成 1 个完整 TryHackMe 路径；了解 CompTIA Security+ 内容 | **最终项目**：上线安全仪表盘 + 写项目总结         | GitHub 项目星级潜力；准备简历和面试话术        |

### 12 周详细计划

#### **第 1 周：环境搭建 + FastAPI 入门 + 安全基础**

**目标**：跑通第一个安全相关 API，建立开发习惯。 **FastAPI 后端**：

- 安装 Python、FastAPI、Uvicorn、Pydantic。
- 学习路由、请求模型、响应模型、Swagger 文档。
- 资源：
  - FastAPI 官方教程（强烈推荐，从这里开始）：https://fastapi.tiangolo.com/tutorial/
  - 快速入门视频（可选）：搜索 “FastAPI Crash Course 2026” 或 Corey Schafer / Traversy Media 的最新视频。

**React 前端**（可选轻度开始）：

- 复习组件思维，创建 Vite + React + TypeScript 项目。
- 资源：Vite 官方指南 https://vite.dev/guide/ + React 官方文档（Hooks 部分）。

**网络安全实践**：

- 注册 TryHackMe（https://tryhackme.com）。
- 开始 **Pre Security** 路径（新版）：https://tryhackme.com/path/outline/presecurity （完成前半部分：计算机基础、网络基础等）。

**实践项目**：

- 实现简单端口扫描 API（使用 socket 模块）。
- 前端：创建一个简单页面调用后端 API。

**预期成果**：

- 后端在 http://127.0.0.1:8000/docs 可正常访问并测试扫描接口。
- TryHackMe 完成 5–8 个房间。
- GitHub 仓库初始化 + 第一版代码提交。

#### **第 2 周：数据库集成 + 简单前端连接**

**目标**：学会持久化扫描结果。 **FastAPI 后端**：

- SQLModel + PostgreSQL 集成、CRUD 操作、依赖注入。
- 把端口扫描结果存入数据库。

**React 前端**：

- useState、useEffect、Axios 调用后端。
- 显示扫描历史列表。

**网络安全实践**：

- 继续 Pre Security + Linux Fundamentals。

**实践项目**：

- 数据库版端口扫描工具 + 前端列表页面。

**预期成果**：

- 能新增/查询扫描记录。
- 前端能展示后端返回的数据。

#### **第 3 周：认证安全 + 基础 UI**

**目标**：加上用户认证，增强安全性意识。 **FastAPI 后端**：

- JWT 认证、依赖注入、错误处理、中间件。
- 资源：FastAPI 官方 Security 部分（https://fastapi.tiangolo.com/tutorial/security/）。

**React 前端**：

- React Router、登录/注册页面、Token 存储。

**网络安全实践**：

- **Web Fundamentals** 路径入门：https://tryhackme.com/path/outline/web （学习 HTTP、Web 工作原理、OWASP Top 10 基础）。

**实践项目**：

- 为扫描 API 添加登录保护。

**预期成果**：

- 只有登录用户才能使用扫描功能。

#### **第 4 周：全栈仪表盘 + 数据可视化（第 1 个里程碑）**

**目标**：做出可交互的 Dashboard。 **FastAPI 后端**：

- 更多扫描端点（WHOIS、简单子域名枚举等）。

**React 前端**：

- TailwindCSS + Chart.js / Recharts 绘制图表。
- 仪表盘布局（扫描按钮、结果展示、历史记录）。

**网络安全实践**：

- Web Fundamentals 继续 + Jr Penetration Tester 入门房间。

**实践项目**：

- **基础安全仪表盘 v0.1**：一键扫描 + 结果可视化 + 历史记录。

**预期成果**：

- 一个能演示给别人的简单全栈应用（本地运行）。

#### **第 5 周：异步 + 日志分析**

**目标**：引入异步，提高工具实用性。 **FastAPI 后端**：

- asyncio、后台任务（或简单 Celery）。

**React 前端**：

- Polling 或简单 WebSocket 实时更新。

**网络安全实践**：

- SOC Level 1 基础（日志分析、SIEM 入门）。

**实践项目**：

- 自动化日志解析工具（Python 脚本 + API + 前端可视化）。

**预期成果**：

- 能上传日志文件并在前台显示分析结果。

#### **第 6 周：高级后端 + 前端完善**

**目标**：优化项目结构和用户体验。 **FastAPI 后端**：

- API 文档美化、CORS、安全中间件优化。

**React 前端**：

- 分页、过滤、暗黑模式、响应式布局。

**网络安全实践**：

- Web Vulnerabilities 实践（SQLi、XSS 等）。

**实践项目**：

- 集成简单 Web 漏洞检查功能。

**预期成果**：

- 项目功能较完整，代码结构清晰。

#### **第 7 周：容器化 + 部署准备**

**目标**：学会生产级部署基础。 **FastAPI 后端**：

- Docker 化后端、环境变量管理。

**React 前端**：

- Vite 构建优化。

**网络安全实践**：

- 继续 SOC Level 1 或 Web Fundamentals 进阶。

**实践项目**：

- 项目 Docker 容器化，能在本地 docker-compose 运行。

**预期成果**：

- 项目能在 Docker 中完整启动。

#### **第 8 周：项目中期里程碑 + 测试**

**目标**：完成可展示版本。 **FastAPI + React**：

- 全栈优化、添加更多安全 API。

**网络安全实践**：

- 完成 Pre Security 全路径。

**实践项目**：

- **安全仪表盘 v1.0**：多页面、图表、基本报告导出。

**预期成果**：

- GitHub 仓库整洁，有详细 README、截图和部署说明。

#### **第 9–10 周：安全专项深化 + 项目迭代**

**目标**：让项目更有“安全特色”。 **FastAPI 后端**：

- 集成 python-nmap、scapy 基础、简单异常检测。

**React 前端**：

- 高级交互、导出 PDF/CSV 报告、“威胁地图”模拟。

**网络安全实践**：

- SOC Level 1 继续 + 1–2 个 CTF 房间。

**实践项目**：

- 增加自动化报告、威胁情报模拟等功能。

**预期成果**：

- 项目具备明显的安全工具属性。

#### **第 11 周：测试 + 文档 + 优化**

**目标**：提升代码质量。 **FastAPI**：

- pytest + httpx 单元测试。

**React**：

- 代码拆分、性能优化。

**网络安全实践**：

- 复习 OWASP Top 10 + CompTIA Security+ 入门内容（可选）。

**实践项目**：

- 完善项目文档、添加模拟测试数据。

**预期成果**：

- 项目可稳定演示，文档齐全。

#### **第 12 周：上线 + 求职准备（最终里程碑）**

**目标**：把项目变成转行武器。 **部署**：

- 后端部署到 Render / Railway（免费），前端 Vercel 或同平台。

**网络安全实践**：

- 完成 1 个完整 TryHackMe 路径，了解 Security+ 知识点。

**实践项目**：

- **最终版安全仪表盘**：上线 + 写项目总结（技术栈、遇到的问题、如何解决、安全意义）。

**求职准备**：

- 优化简历（突出开发 + 安全实践）。
- 准备面试话术（项目介绍、FastAPI 优势、OWASP 理解等）。

**预期成果**：

- 项目在线可访问。
- GitHub 仓库专业。
- 初步具备投递“初级安全开发 / 自动化安全工程师 / SOC 分析师（带开发背景）”的实力。

### 额外资源汇总

- **FastAPI**：官方教程 https://fastapi.tiangolo.com/tutorial/
- **React + Vite + TypeScript**：Vite 指南 https://vite.dev/guide/ + React 19 最新教程（搜索 “React 19 Crash Course 2026”）
- **全栈结合**：搜索 “FastAPI React fullstack tutorial 2026” 或参考 GitHub 示例项目。
- **网络安全**：TryHackMe Pre Security（https://tryhackme.com/path/outline/presecurity）、Web Fundamentals（https://tryhackme.com/path/outline/web）、SOC Level 1。
- **认证**（可选 4–6 个月后）：CompTIA Security+ 官方 https://www.comptia.org/certifications/security + Professor Messer 免费视频。

**Day 1（今天 / 明天）：环境准备 + FastAPI Hello World（1.5–2 小时）**

- 确认 Python 版本（推荐 3.11+）：运行 python --version。

- 安装必要包：

  ```
  pip install fastapi uvicorn pydantic
  ```

- 创建项目文件夹 

  cyber-security-dashboard，初始化 Git 仓库：

  ```
  git init
  ```

- 创建 main.py，复制我之前给你的 Hello World + 端口扫描代码（或从下面简化版开始）。

- 运行后端：

  ```
  uvicorn main:app --reload
  ```

- 访问 http://127.0.0.1:8000 和 http://127.0.0.1:8000/docs 测试接口。

- 资源：

  - FastAPI 官方教程（从这里开始，非常清晰）：https://fastapi.tiangolo.com/tutorial/
  - FastAPI 官方学习入口：https://fastapi.tiangolo.com/learn/

**预期**：后端成功启动，能在 Swagger 界面看到 / 和 /scan 接口。

**Day 2：完善端口扫描 API + 测试（1.5–2 小时）**

- 改进端口扫描功能：支持自定义端口列表、超时设置、返回更友好信息。
- 添加错误处理（例如目标不可达时返回提示）。
- 测试不同 target（先用 127.0.0.1，再试本地其他服务端口，或安全地测试自己控制的服务器）。
- 资源：Python 端口扫描基础概念（可搜索 “Python socket port scanner tutorial 2026”）。
- **小任务**：把代码 commit 到 GitHub，写简单 README（说明这是 Week 1 端口扫描后端）。

**预期**：能成功扫描并返回开放端口列表。

**Day 3：创建 React 前端项目 + 简单调用后端（2 小时）**

- 创建 React + TypeScript + Vite 项目：

  Bash

  ```
  npm create vite@latest frontend -- --template react-ts
  cd frontend
  npm install
  npm run dev
  ```

- 安装 Axios 用于调用后端：

  Bash

  ```
  npm install axios
  ```

- 在 React 中创建一个简单页面：输入 IP/域名 + 端口列表，点击按钮调用后端 /scan 接口，并显示结果。

- 资源

  ：

  - Vite + React + TypeScript 设置指南：https://vite.dev/guide/
  - React 19 基础（Hooks）：搜索 “React 19 Crash Course 2026” 或官方文档。

**预期**：前端页面能成功调用后端 API 并展示扫描结果（即使界面很简单也没关系）。

**Day 4：TryHackMe 安全基础学习（1.5–2 小时）**

- 注册/登录 TryHackMe：https://tryhackme.com

- 开始 

  Pre Security

   路径（新版）：

  - 完成 **Section 1**：Introduction to Cyber Security（Offensive/Defensive Security Intro + Careers in Cyber）。
  - 开始 **Section 2**：Network Fundamentals（What is Networking? + Intro to LAN）。

- 资源

  ：

  - Pre Security 路径大纲：https://tryhackme.com/path/outline/presecurity

**预期**：完成至少 4–6 个房间，理解网络安全的基本概念（进攻 vs 防御、职业方向、网络基础）。

**Day 5：前后端简单连接 + 代码优化（2 小时）**

- 在 React 中优化调用（添加 loading 状态、错误提示）。
- 后端添加 CORS 支持（允许前端调用）。
- 复习 FastAPI 路由、Pydantic 模型的使用。
- **小任务**：把前后端代码都 commit 到 GitHub。

**预期**：前后端能基本连通（前端点击按钮能触发扫描并显示结果）。

**Day 6：TryHackMe 继续 + 复盘（1.5–2 小时）**

- 继续 Pre Security 路径：
  - 完成 Network Fundamentals 剩余部分（OSI Model、Packets & Frames 等）。
  - 如果时间够，开始 How The Web Works 部分（DNS、HTTP）。
- 复盘本周学到的知识：用 Notion 或 Markdown 笔记记录“今天卡住的问题 + 如何解决”。

**Day 7（周末）：总结 + 小优化（2–3 小时）**

- 完善项目：给前端加一点样式（即使只用内联样式也行）。
- 写详细 README.md（项目介绍、技术栈、如何运行前后端）。
- 整体复盘：
  - 哪些知识掌握得比较好？
  - 哪里还比较吃力（FastAPI？React？端口扫描逻辑？）。
  - 下周想重点加强什么？