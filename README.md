[English](./README_EN.md) | [中文](./README.md)

# OPC Content QA — 教授级一人公司内容全维质检官

> An evidence-based, professor-level Content QA Skill for One-Person Company (OPC) creators and solo founders. Audits **scripts, storyboards, finished videos (local `.mp4`/`.mov` & online URLs), and image-text carousels** across cognitive psychology, retention pacing, anti-AI voice, UI safe zones, multi-platform compliance, and OPC low-cost execution.

**`opc-content-qa`** 把 **8 大死忠粉认知偏差（Tuan Le）**、**HKRR 与 12 点留存时钟 + 去 AI 味审计**、**6 类 Hook 机制与广告露出时机**、**信息流 UI 安全区实测**、**6 大平台合规与置顶评论承接** 以及 **OPC 低成本可拍性与后台掉粉归因** 融合成一套可落地的循证审片流水线。

---

## 实测效果预览（Visual & Audit Preview）

<table>
  <tr>
    <td width="270" align="center" valign="top">
      <img src="./assets/demo-safezone-check.png" width="240" alt="9:16 Feed UI Safe-Zone Check Demo" />
      <br />
      <sub><code>inspect_video.py</code> 自动绘制的 9:16 信息流安全区实测（红框：顶部 14% / 底部 35% 遮挡区；橙框：右侧 15% 互动栏；绿框：安全区）</sub>
    </td>
    <td valign="top">
      <strong>典型发前审片输出示例（口播 / 成片）</strong>
      <ul>
        <li><strong>总评定级</strong>：<code>C (33/100, Provisional)</code> — 触发 <code>RL-3 前 2 秒裸奔</code>、<code>RL-4 Name Test 失败</code>、<code>RL-7 AI 腔过重</code></li>
        <li><strong>Top 1 高杠杆手术</strong>：砍掉前 20 秒背景铺垫与“我不想装……”防御词，0–2 秒直接亮出书面/录屏实证</li>
        <li><strong>Top 2 去 AI 味与呼吸感</strong>：删掉“不是X而是Y”对称排比与 53 字超长句，单句压进 <code>&lt;= 27 字</code>，补入真实生活细节</li>
        <li><strong>Top 3 平台安全区与合规</strong>：把底部撞入红色 UI 区的字幕抬升至绿框中上区；替换极限词与硬导流词，改用合规置顶评论投票（<code>扣 1 / 2 / 3</code>）</li>
      </ul>
    </td>
  </tr>
</table>

---

## 核心特性（What It Audits）

1. **四态内容全覆盖（4 Formats）**
   - **A. 文本 / 口播稿**：标题、封面文案、开场 Hook、口播草稿、长图文正文。
   - **B. 分镜 / 镜头表**：景别与时长分配、双轨同步、`L1/L2/L3` 单人低成本可拍性检查。
   - **C. 成片视频（本地 & 在线）**：调用 `./scripts/inspect_video.py` 自动抽取 `0.0s–2.0s` 高频首帧、分离 `audio.mp3` 音轨、生成 9:16 安全区或 3:4 裁切预警图与全景抽样拼图，实现“看帧 + 听音轨”物理实测；在线链接则结合首帧/字幕抽样与评论区交叉验证。
   - **D. 图文笔记 / 多图轮播**：逐张看图检验 `P1` 首图信息流缩略抗打度（`<= 7–9` 字、反差、3:4 画幅）、`P1→Pn` 翻页钩子与图文互补分工。
2. **双模式审片（Pre-Flight vs. Post-Publish）**
   - **发前严审模式**：用冷启动零粉丝滤镜死磕前 2 秒与 7 条致命红线。
   - **已发布复盘模式**：拆解**收藏/点赞比**与**转发/点赞比**、做高赞评论交叉验证（Comment Forensics），并给出“已爆发引擎归因 + 普通 OPC 抄作业避坑点”。
3. **循证与高杠杆原则**
   - **Unknown ≠ Pass**：看不见画面或听不到音轨的维度严格标为 `Unknown`，绝不脑补放行。
   - **7 条致命红线（`RL-1` ~ `RL-7`）**：反序出丑、空心诱饵、前 2 秒/首图裸奔、竞品替换无违和（Name Test 失败）、成果无代价/高摩擦、广告味过早暴露、严重 AI 腔/零个人指纹——触发即降为 **C**。
   - **Top 3 最高杠杆改法 + Drop-in Rewrites**：每次只抓提分最大的前 3 刀，并直接交付可替换标题、前 2 秒分镜/口播与合规置顶承接文案。

---

## 安装与环境要求（Installation & Prerequisites）

### 1. 环境依赖
- **纯文本 / 分镜 / 图文审片**：无需额外依赖，任意支持 `SKILL.md` 的 AI Agent 即可直接使用。
- **本地成片视频物理审片（`scripts/inspect_video.py`）**：需要本机已安装：
  - `python3`（3.10+）
  - `ffmpeg` 与 `ffprobe`（macOS 可通过 `brew install ffmpeg` 安装；Ubuntu/Debian 可用 `sudo apt install ffmpeg`）

### 2. 安装方式

**方式一：克隆到本地全局 Skills 目录（支持 Antigravity / Codex / OpenClaw / Claude Code）**

```bash
# Antigravity / Codex / 通用 .agents 目录
git clone https://github.com/janjay0401-ops/opc-content-qa.git ~/.agents/skills/opc-content-qa

# 如果你使用 Claude Code
git clone https://github.com/janjay0401-ops/opc-content-qa.git ~/.claude/skills/opc-content-qa
```

**方式二：使用 `skills` CLI（上传 GitHub 后适用）**

```bash
npx skills add janjay0401-ops/opc-content-qa
```

---

## 快速开始（Usage）

### 在对话中直接触发
对你的 AI Agent 发送以下任意指令（附上草稿、图片、本地视频路径或在线视频链接）：

- `用 opc-content-qa 帮我质检这条口播稿，目标平台小红书，目的破圈拉新`
- `帮我审一下这个分镜表，看看前 2 秒会不会触发广告免疫，有没有太费钱的镜头`
- `帮我把这段成片 demo.mp4 按抖音发前标准做物理审片，指出 Top 3 必改刀`
- `帮我看下这组 6 张小红书图文笔记（P1-P6），重点查首图缩略和翻页节奏`
- `帮我复盘这条已发布爆款，拆出它的留存引擎和普通个人创作者怎么低成本抄作业`

> 提示：填写 [brand-context-template.md](./references/brand-context-template.md) 并一并提供给 Agent，可显著提升 **Name Test（差异化测试）**、**内群体黑话** 与 **个人口癖去 AI 味** 的质检精度。

### 独立运行物理抽帧与安全区检查脚本

```bash
cd ~/.agents/skills/opc-content-qa
python3 ./scripts/inspect_video.py "/path/to/video.mp4" --platform xhs
```

支持 `--platform` 参数：`xhs` / `douyin` / `channels` / `bilibili` / `tiktok` / `youtube` / `general`。

脚本会输出 JSON 结果并生成以下文件供查验：
- `audio.mp3`（自动截取前 120s 音轨）与 `mean_volume` / `max_volume` / `likely_silent` / `clipping_risk` 统计
- `open_0_0.0s.png` ~ `open_4_2.0s.png`（前 2 秒高频首帧）
- `opening_safezone_check.png`（竖屏 9:16 信息流遮挡安全区线框，或横屏/方图的小红书 3:4 中心裁切预览）
- `body_00_*.png` + `contact_sheet.png`（正文与结尾抽样拼图）

---

## 目录结构（Repository Structure）

```text
opc-content-qa/
├── SKILL.md                                     # 教授级 5 步质检主协议与 7 条红线入口
├── README.md                                    # 中文使用指南与安装说明
├── README_EN.md                                 # 英文使用指南（English Documentation）
├── LICENSE                                      # CC BY-NC 4.0 协议文本
├── NOTICE.md                                    # 上游理论与开源项目署名致谢
├── .gitignore
├── assets/
│   └── demo-safezone-check.png                  # 9:16 信息流安全区检查示例图
├── references/
│   ├── cognitive-bias-rubric.md                 # 8 大认知偏差、6 类 Hook 机制、转化心理量表
│   ├── retention-and-voice-audit.md             # 体裁校准、HKRR & 12 点时钟 / <=20s 微节奏、去 AI 味 3 遍审计
│   ├── stage-checklists.md                      # Mode 1/2/3 权重矩阵、7 条红线、S/A/B/C 评级与 A–E 检查表
│   ├── image-carousel-checklist.md              # 图文笔记 P1 首图抗打度、P1→Pn 翻页节奏与图文分工规范
│   ├── platform-compliance-and-funnel.md        # 6 大平台违禁词/导流扫雷、AIGC 声明与置顶承接模板
│   ├── opc-feasibility-and-analytics.md         # L1/L2/L3 拍摄成本降级、切片复用与后台掉粉归因表
│   └── brand-context-template.md                # 可选 OPC 品牌与个人表达指纹模板
└── scripts/
    └── inspect_video.py                         # ffprobe/ffmpeg 抽帧、音频提取与安全区渲染脚本
```

---

## 协议与致谢（License & Attribution）

- 本项目基于 **CC BY-NC 4.0（署名 - 非商业性使用 4.0 国际许可协议）** 发布，详见 [LICENSE](./LICENSE)。
- 理论架构与部分方法论融合并改编自多个优秀社区作品（包括 Tuan Le、`Jamailar/high-retention-video-script` / `dontbesilent2025/dbskill`、`PostPlusAI/hook-skills`、`coreyhaines31/marketingskills`、`Insightful-Pipe/content-creative-skills`），完整署名与改写说明请见 [NOTICE.md](./NOTICE.md)。
