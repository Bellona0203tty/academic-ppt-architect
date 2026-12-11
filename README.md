# Academic PPT Architect (`academic-ppt-architect`)

> **专为医学卫生政策与学术汇报打造的 AI Agent Skill 与可编辑 PPT 自动化引擎**  
> An AI Agent Skill & Editable `python-pptx` Generation Engine tailored for Academic, Health Policy, and Peking Union Medical College (PUMC) style presentations.

## ✨ 核心特性 (Key Features)

1. **双维度灵活路由（场景 × 配色）：**
   - **三大汇报场景：** 课程汇报 (`Course`, 10–15 min) / 课题组培训 (`Training`, 45–90 min) / 开题与中期答辩 (`Defense`, 15–20 min)
   - **三套纯白学术配色：** 协和红 (`pumc_red`, `#990000`) / 协和绿 (`pumc_green`, `#1B5E20`) / 淡蓝色 (`light_blue`, `#1E4E8C`)
2. **学术排版与“反 AI 味”铁律：**
   - 中文锁定 **`微软雅黑`**，英文、数字与统计符号自动切换 **`Times New Roman`**。
   - 右上角动态进度面包屑导航，剔除底部套路化小结框。
3. **可视化逻辑强制映射：**
   - 时间演进 → 时间轴；多方对比 → 热力图/雷达图；机制框架 → 同心圆/层轴耦合图/泳道图；文献筛选 → PRISMA/桑基图。

## 🚀 快速开始 (Quick Start)

```bash
pip install -r requirements.txt -i https://pypi.tuna.tsinghua.edu.cn/simple
python examples/quick_demo.py
```
