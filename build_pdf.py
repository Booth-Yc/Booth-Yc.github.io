#!/usr/bin/env python3
"""按 /Users/shiyong/Desktop/杨晨.pdf 的版式，融合在线简历最新内容，生成 BOSS 直聘用 PDF。"""
import base64
from pathlib import Path
from playwright.sync_api import sync_playwright

ROOT = Path('/Users/shiyong/WorkBuddy/2026-12-03-02-11-17/portfolio/resume-site')
PHOTO = Path('/tmp/pdf-imgs/image-001.png')
OUT_HTML = ROOT / 'pdf-resume.html'
OUT_PDF = Path('/Users/shiyong/Desktop/杨晨_FDE_AI应用落地_简历.pdf')

photo_b64 = base64.b64encode(PHOTO.read_bytes()).decode()

# 圆形图标（白色线条，深蓝底）
ICONS = {
    'user': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-7 8-7s8 3 8 7"/></svg>',
    'cap': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M2 9l10-5 10 5-10 5-10-5z"/><path d="M6 11.5V17c0 1.7 2.7 3 6 3s6-1.3 6-3v-5.5"/><path d="M22 9v6"/></svg>',
    'case': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="7" width="20" height="14" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/><path d="M2 13h20"/></svg>',
    'list': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 6h13M8 12h13M8 18h13"/><circle cx="3.5" cy="6" r="1"/><circle cx="3.5" cy="12" r="1"/><circle cx="3.5" cy="18" r="1"/></svg>',
    'star': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2l2.4 6.6L21 11l-6.6 2.4L12 20l-2.4-6.6L3 11l6.6-2.4L12 2z"/></svg>',
    'grid': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>',
    'thumb': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M7 10v11H4a2 2 0 0 1-2-2v-7a2 2 0 0 1 2-2h3z"/><path d="M7 10l4.5-7a2 2 0 0 1 3.5 1.4V9h4.5a2 2 0 0 1 2 2.4l-1.6 7A2 2 0 0 1 18 20H7"/></svg>',
}

def sec_title(icon, text):
    return f'<div class="sec-head"><span class="sec-ico">{ICONS[icon]}</span><h2>{text}</h2></div>'

HTML = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<title>杨晨 · FDE / AI 应用落地工程师 · 简历</title>
<style>
  @page {{ size: A4; margin: 15mm 16mm 14mm 16mm; }}
  * {{ box-sizing: border-box; margin: 0; padding: 0; }}
  :root {{ --navy: #1B2B54; --ink: #1f2430; --sub: #555b66; --line: #1B2B54; }}
  body {{
    font-family: -apple-system, "PingFang SC", "Hiragino Sans GB", "STHeiti", "Microsoft YaHei", sans-serif;
    color: var(--ink);
    font-size: 10.5px;
    line-height: 1.62;
    -webkit-print-color-adjust: exact;
    print-color-adjust: exact;
  }}
  a {{ color: var(--navy); text-decoration: none; }}

  /* Section header: navy circle icon + navy bold title */
  .sec-head {{ display: flex; align-items: center; gap: 9px; margin: 0 0 9px; }}
  .sec-ico {{
    width: 25px; height: 25px; border-radius: 50%;
    background: var(--navy); color: #fff;
    display: inline-flex; align-items: center; justify-content: center;
    flex: 0 0 auto;
  }}
  .sec-ico svg {{ width: 15px; height: 15px; }}
  .sec-head h2 {{ font-size: 14px; font-weight: 700; color: var(--navy); letter-spacing: .02em; }}
  .sep {{ border: none; border-top: 1.5px dotted rgba(27,43,84,.65); margin: 10px 0; }}

  /* Personal info */
  .info-wrap {{ display: flex; justify-content: space-between; align-items: flex-start; gap: 14px; }}
  .info-main {{ flex: 1; }}
  .info-grid {{ display: grid; grid-template-columns: 1fr 1fr; column-gap: 18px; row-gap: 4px; }}
  .info-grid .kv {{ display: flex; gap: 6px; }}
  .info-grid .k {{ color: var(--sub); white-space: nowrap; }}
  .info-grid .v {{ color: var(--ink); }}
  .name-line {{ display: flex; align-items: baseline; gap: 14px; margin-bottom: 6px; }}
  .name {{ font-size: 17px; font-weight: 700; color: var(--navy); }}
  .target {{ font-size: 11.5px; font-weight: 600; color: var(--navy); }}
  .photo {{ width: 78px; height: 104px; object-fit: cover; border-radius: 2px; border: 1px solid #d5d9e2; flex: 0 0 auto; }}
  .summary {{ margin-top: 9px; color: #2a2f3a; font-size: 10.3px; line-height: 1.65; }}
  .summary b {{ color: var(--navy); }}

  /* Education */
  .edu-row {{ display: flex; justify-content: space-between; align-items: baseline; font-size: 11.5px; font-weight: 600; margin-bottom: 4px; }}
  .edu-row .school {{ color: var(--ink); }}
  .edu-row .major {{ color: var(--navy); }}
  .course {{ color: #2a2f3a; font-size: 10.3px; }}

  /* Generic list */
  ul.pts {{ list-style: none; }}
  ul.pts li {{ position: relative; padding-left: 13px; margin-bottom: 3px; }}
  ul.pts li::before {{ content: "•"; position: absolute; left: 1px; color: var(--navy); font-weight: 700; }}
  b.hl {{ color: var(--navy); font-weight: 700; }}

  /* Capability blocks */
  .cap-item {{ margin-bottom: 4px; }}
  .cap-item .cap-t {{ font-weight: 700; color: var(--navy); }}
  .cap-item .cap-d {{ color: #2a2f3a; }}
  .tag-line {{ margin-top: 6px; font-size: 10px; color: var(--sub); }}
  .tag-line b {{ color: var(--navy); }}

  /* Works */
  .work {{ margin-bottom: 6px; }}
  .work-hd {{ display: flex; align-items: baseline; gap: 7px; margin-bottom: 2px; }}
  .work-no {{ font-size: 9.5px; font-weight: 700; color: #fff; background: var(--navy); border-radius: 3px; padding: 1px 5px; }}
  .work-name {{ font-size: 11.3px; font-weight: 700; color: var(--navy); }}
  .work-sub {{ font-size: 9.8px; color: var(--sub); }}
  .work-desc {{ color: #2a2f3a; font-size: 10.2px; }}
  .work-meta {{ font-size: 9.4px; color: var(--sub); margin-top: 2px; }}
  .work-meta .tech {{ color: var(--navy); }}
  .work-links {{ margin-top: 2px; font-size: 9.3px; }}
  .work-links a {{ margin-right: 10px; border-bottom: .5px solid rgba(27,43,84,.4); }}

  /* Experience */
  .exp {{ margin-bottom: 9px; }}
  .exp-hd {{ display: flex; justify-content: space-between; align-items: baseline; gap: 10px; margin-bottom: 2px; }}
  .exp-when {{ font-size: 11px; font-weight: 700; color: var(--navy); white-space: nowrap; }}
  .exp-com {{ font-size: 11.3px; font-weight: 700; color: var(--ink); flex: 1; }}
  .exp-role {{ font-size: 10.3px; color: var(--navy); font-weight: 600; }}
  .exp-sub {{ font-size: 9.7px; color: var(--sub); margin-bottom: 3px; }}
  .exp-label {{ font-weight: 700; color: var(--navy); }}
  .exp p {{ color: #2a2f3a; font-size: 10.2px; margin-bottom: 3px; }}
  .badges {{ margin-top: 4px; display: flex; flex-wrap: wrap; gap: 4px; }}
  .badges span {{ font-size: 9px; color: var(--navy); border: 1px solid rgba(27,43,84,.3); border-radius: 999px; padding: 1px 6px; }}

  /* Principles */
  ol.principles {{ list-style: none; counter-reset: p; }}
  ol.principles li {{ position: relative; padding-left: 20px; margin-bottom: 4px; counter-increment: p; color: #2a2f3a; }}
  ol.principles li::before {{ content: counter(p) "."; position: absolute; left: 0; color: var(--navy); font-weight: 700; }}
  ol.principles b {{ color: var(--navy); }}

  .page-break {{ break-before: page; }}
  .avoid {{ break-inside: avoid; }}
</style>
</head>
<body>

<!-- ============ PAGE 1 ============ -->
<div class="sec avoid">
  {sec_title('user', '个人信息')}
  <div class="info-wrap">
    <div class="info-main">
      <div class="name-line"><span class="name">杨晨</span><span class="target">求职方向：FDE / AI 应用落地工程师</span></div>
      <div class="info-grid">
        <div class="kv"><span class="k">出生年月：</span><span class="v">2004 年 10 月</span></div>
        <div class="kv"><span class="k">籍贯：</span><span class="v">甘肃庆阳</span></div>
        <div class="kv"><span class="k">毕业院校：</span><span class="v">西安科技大学 · 工程力学（2025 届）</span></div>
        <div class="kv"><span class="k">期望城市：</span><span class="v">深圳 · 可接受驻场出差</span></div>
        <div class="kv"><span class="k">手机号码：</span><span class="v">15569711027</span></div>
        <div class="kv"><span class="k">邮箱：</span><span class="v">yangchen1260848399@gmail.com</span></div>
        <div class="kv"><span class="k">备用邮箱：</span><span class="v">yangchen1260848399@163.com</span></div>
        <div class="kv"><span class="k">GitHub：</span><span class="v">github.com/Booth-Yc</span></div>
      </div>
      <div class="summary">
        <b>个人概述：</b>工程力学出身，跑得通 SolidWorks → HyperMesh → Ansys 全链路；在真实客户场景里练出从需求洞察到落地交付的完整打法；现在每天用 <b>Codex、Claude、WorkBuddy</b> 做 AI Coding，把想法快速变成可运行、可演示的开源作品。持续关注 Agent、RAG、多模态、Vibe Coding 与 AI + 云计算前沿，目标是让技术真正走进客户现场、产生业务价值的 <b>FDE / AI 应用落地</b>。
      </div>
    </div>
    <img class="photo" src="data:image/png;base64,{photo_b64}" alt="证件照">
  </div>
</div>

<hr class="sep">

<div class="sec avoid">
  {sec_title('cap', '教育背景')}
  <div class="edu-row">
    <span>2021 年 9 月 — 2025 年 7 月</span>
    <span class="school">西安科技大学</span>
    <span class="major">工程力学 · 工学学士</span>
  </div>
  <div class="course">主修课程：理论力学、材料力学、大学物理、高等数学、复变函数、力学仿真；系统接受 CAE 全流程训练（SolidWorks / HyperMesh / Ansys）。</div>
</div>

<hr class="sep">

<div class="sec avoid">
  {sec_title('list', '核心能力')}
  <div class="cap-item"><span class="cap-t">01 / 工程与 CAE：</span><span class="cap-d">SolidWorks 三维建模、HyperMesh 网格离散与前处理、Ansys 求解分析与结果后处理；把模糊工程问题转成可量化、可验证的路径。</span></div>
  <div class="cap-item"><span class="cap-t">02 / AI 快速实现：</span><span class="cap-d">高频使用 Codex / Claude / WorkBuddy 独立开发应用；RAG、Agent 编排、流式生成、降级容灾均落到开源作品，短时间做出可演示原型验证想法；作品全部开源，可运行、可追溯。</span></div>
  <div class="cap-item"><span class="cap-t">03 / 现场与交付：</span><span class="cap-d">全周期项目管理（意向对接 → 交付 → 复盘），预判风险节点；用 5why 定位真实卡点，协调内外部技术资源；作为客户「内部代言人」串联策划 / 运营 / 技术 / 财务；合作伙伴视角，先帮客户解决问题。</span></div>
  <div class="cap-item"><span class="cap-t">04 / 自媒体能力：</span><span class="cap-d"><b>拍摄</b>（选题、机位布光）、<b>出镜</b>（镜头表达、口播讲解）、<b>剪辑</b>（节奏、字幕与封面包装）、<b>日常账号运营</b>（发布排期、互动维护与数据复盘）全链路独立完成，持续把技术与产品内容转化为面向公众的传播产出。</span></div>
  <div class="tag-line"><b>日常主力 / AI Frontier：</b>Codex · Claude · WorkBuddy —— 持续关注 Agent、RAG、多模态、Vibe Coding 与 AI + 云计算带来的企业计算、存储与大模型需求爆发，坚持用工具把认知变成真实产出。</div>
</div>

<hr class="sep">

<div class="sec">
  {sec_title('grid', '开源作品')}
  <p style="color:#2a2f3a;margin-bottom:7px;">四个作品围绕「把工程与行业 know-how 用 AI 固化成工具」——知识助手、报告 Agent、生图工具、跨平台发布工作台，全部开源可检验，其中三个可在浏览器直接上手。</p>

  <div class="work avoid">
    <div class="work-hd"><span class="work-no">01</span><span class="work-name">CAE Copilot</span><span class="work-sub">· 仿真知识助手（RAG）</span></div>
    <div class="work-desc">检索 168 条真实工程知识后由大模型综合作答，标记「有帮助」的问答沉淀进数据库——越用越准；免登录、无需 API Key。</div>
    <div class="work-meta"><span class="tech">技术栈：</span>RAG · TF-IDF · LLM 流式生成 · 反馈沉淀</div>
    <div class="work-links"><a href="https://cae-copilot-ai.app.workbuddy.host/?sharecode=SD5NS6R2EC&v=2">在线体验：cae-copilot-ai.app.workbuddy.host</a><a href="https://github.com/Booth-Yc/cae-knowledge-assistant">GitHub：Booth-Yc/cae-knowledge-assistant</a></div>
  </div>

  <div class="work avoid">
    <div class="work-hd"><span class="work-no">02</span><span class="work-name">SimReport Agent</span><span class="work-sub">· 仿真报告自动生成（Agent）</span></div>
    <div class="work-desc">输入仿真工况 CSV，Agent 自动完成任务分解、统计分析、异常检测与安全判据筛查，生成结构化报告，执行轨迹全程可追溯；计算归代码、解读归模型，模型失败自动降级。</div>
    <div class="work-meta"><span class="tech">技术栈：</span>Python · Agent 编排 · AI 解读 · 降级容灾</div>
    <div class="work-links"><a href="https://simreport-ai.app.workbuddy.host/?sharecode=LXKIXXAZ37">在线体验：simreport-ai.app.workbuddy.host</a><a href="https://github.com/Booth-Yc/sim-report-agent">GitHub：Booth-Yc/sim-report-agent</a></div>
  </div>

  <div class="work avoid">
    <div class="work-hd"><span class="work-no">03</span><span class="work-name">碉堡了 · 生图助手</span><span class="work-sub">· macOS 桌面应用</span></div>
    <div class="work-desc">用 AppleScript + Shell 做的原生 macOS 生图工具：输入文字或粘贴参考图，一键生成并自动打开；密钥走环境变量，安全规范。</div>
    <div class="work-meta"><span class="tech">技术栈：</span>AppleScript · Shell · HTTP API · 安全实践</div>
    <div class="work-links"><a href="https://booth-yc.github.io/diaobao-image-app/">在线介绍：booth-yc.github.io/diaobao-image-app</a><a href="https://github.com/Booth-Yc/diaobao-image-app">GitHub：Booth-Yc/diaobao-image-app</a></div>
  </div>

  <div class="work avoid">
    <div class="work-hd"><span class="work-no">04</span><span class="work-name">一稿四方</span><span class="work-sub">· Multi-Post Studio，跨平台桌面软件</span></div>
    <div class="work-desc">一次编辑母版，按小红书 / 抖音 / B站 / 视频号各自规则自动适配字段与上限，再映射到各平台发布表单；Mac / Windows 双端，登录态本机加密不上传服务器；附 HR 可直接上手的在线预览。</div>
    <div class="work-meta"><span class="tech">技术栈：</span>Tauri 2.0 · React 19 · Playwright · AES-256-GCM · 字段映射</div>
    <div class="work-links"><a href="https://booth-yc.github.io/multi-post-studio/">在线预览：booth-yc.github.io/multi-post-studio</a><a href="https://github.com/Booth-Yc/multi-post-studio">GitHub：Booth-Yc/multi-post-studio</a></div>
  </div>
</div>

<!-- ============ PAGE 2 ============ -->
<div class="page-break"></div>

<div class="sec">
  {sec_title('case', '工作经历')}

  <div class="exp avoid">
    <div class="exp-hd"><span class="exp-when">2026.5 — 2026.11</span><span class="exp-com">阿里巴巴 · 客户场景</span></div>
    <div class="exp-role">客户开发与价值交付</div>
    <div class="exp-sub">大型平台体系 · 从客户开发到促单成交的完整方法论</div>
    <p>在大型平台体系内跑通「客户开发 → 客户约访 → 需求挖掘 → 推进节奏 → 促单成交」的完整链路，沉淀出一套可复用的客户经营方法：</p>
    <ul class="pts">
      <li><b class="hl">客户开发：</b>先筛「画像准」的客户，预算、决策人、合作意识、真实痛点四项缺一不可，质量比数量更重要；</li>
      <li><b class="hl">客户约访：</b>归纳不同画像客户的特点，用痛点切入约访，面谈时按「过去 / 现在 / 将来」三段式层层挖掘真实痛点与需求；</li>
      <li><b class="hl">需求匹配与推进：</b>让方案与产品对应需求，有预算就推进成单；客户需要内部讨论，就拿到具体时间、确定二次沟通，以三天、两周、一个月为节点主动推进，而不是一味等客户打来——每次推进都必须给到下一步的截止时间，否则这个客户就不成熟；</li>
      <li><b class="hl">促单成交：</b>直面问题、站在客户角度帮其解决，用「痛点会造成损失 + 促销时间窗口 + 同行案例」三种方式推动成交。</li>
    </ul>
    <p>这套方法的核心不是推销，而是「先诊断真实问题、再匹配价值」——与 FDE 深入现场、定位卡点、对结果负责的内核一致，也是把业务理解迁移到技术方案交付的起点。</p>
    <div class="badges"><span>客户画像</span><span>痛点挖掘</span><span>需求诊断</span><span>价值匹配</span><span>节奏推进</span><span>促单成交</span></div>
  </div>

  <div class="exp avoid">
    <div class="exp-hd"><span class="exp-when">2025.5 — 2026.5</span><span class="exp-com">深圳英派科特广告传媒</span></div>
    <div class="exp-role">商务 · 客户第一负责人</div>
    <div class="exp-sub">全周期项目管理 · 跨团队协调</div>
    <p><span class="exp-label">主要职责：</span>独立多渠道开发客户，作为指定客户第一负责人跑通合同签订 → 项目启动 → 执行跟进 → 效果复盘 → 回款全流程；作为客户「内部代言人」与公司策划、运营、设计、财务部门协调，确保项目按时高质量达成。</p>
    <p><span class="exp-label">工作成果：</span>用 <b class="hl">5why</b> 定位客户增量卡点，协调内部技术与客户技术运营提供数据支撑，实现 <b class="hl">ROI 10%、量级 100% 增长</b>；开拓河马剧场、小猿搜题、洋葱学园等 <b class="hl">3 家全新大客户及 15 家中小客户</b>；累计投标 15 次中标 12 次（<b class="hl">中标率 80%</b>），2026 年客户续约率 <b class="hl">100%</b>、0 客诉。</p>
    <div class="badges"><span>全周期项目</span><span>5why 定位</span><span>跨团队协调</span><span>结果导向</span></div>
  </div>

  <div class="exp avoid">
    <div class="exp-hd"><span class="exp-when">2022.9 — 2024.4</span><span class="exp-com">中国移动临潼分公司</span></div>
    <div class="exp-role">校园营销大使 · 团队统筹</div>
    <div class="exp-sub">市场调研 · 培训管理 · 数据督导</div>
    <p><span class="exp-label">主要职责：</span>市场调研与策略制定、团队组建培训与激励、现场管理与资源动态调配、数据监控与督导、对外协调与关系维护，确保营销活动合规高效开展。</p>
    <p><span class="exp-label">工作成果：</span>调研发现学生办卡卡点并针对性讲解政策、联合各学院学生会达成合作，本校区新生市场占有率 <b class="hl">70%+</b>；凭借售后与信用背书，退卡率 <b class="hl">15%</b>（行业平均 45%）、复购率 <b class="hl">70%</b>（行业平均 30%）。团队连续三年「最佳营销团队」，个人连续两年「最佳校园营销大使」。</p>
    <div class="badges"><span>团队管理</span><span>数据驱动</span><span>资源调配</span></div>
  </div>
</div>

<hr class="sep">

<div class="sec avoid">
  {sec_title('thumb', '做事方式 / 自我评价')}
  <ol class="principles">
    <li><b>全周期负责：</b>从意向对接到交付复盘，精准把握关键节点、协调内外团队、预判技术适配性与合规风险，推动项目安全落地。</li>
    <li><b>合作伙伴视角：</b>以给客户创造价值、提供增值服务为出发点寻求合作，而非买卖对立，客户接受度更高。</li>
    <li><b>韧性与攻坚：</b>能承受复杂场景与项目不确定性，把压力转化为深入梳理需求、协同团队打磨方案的动力，推动多个复杂项目签约与回款。</li>
    <li><b>结果导向 · 自驱：</b>目标感强、主动攻坚，同时保持对新技术的热情与快速学习能力，持续把认知变成真实产出。</li>
  </ol>
</div>

<hr class="sep">

<div class="sec avoid" style="font-size:9.8px;color:#2a2f3a;">
  <b style="color:var(--navy);">在线简历与作品集：</b>booth-yc.github.io &nbsp;|&nbsp; <b style="color:var(--navy);">GitHub：</b>github.com/Booth-Yc &nbsp;|&nbsp; <b style="color:var(--navy);">邮箱：</b>yangchen1260848399@gmail.com &nbsp;|&nbsp; <b style="color:var(--navy);">手机：</b>15569711027
</div>

</body>
</html>
'''

OUT_HTML.write_text(HTML, encoding='utf-8')
print('wrote html:', OUT_HTML, len(HTML), 'chars')

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    page = b.new_page()
    page.goto(OUT_HTML.as_uri(), wait_until='load')
    page.wait_for_timeout(300)
    page.pdf(path=str(OUT_PDF), format='A4', print_background=True,
             display_header_footer=False, prefer_css_page_size=True)
    b.close()
print('wrote pdf:', OUT_PDF, OUT_PDF.stat().st_size, 'bytes')
