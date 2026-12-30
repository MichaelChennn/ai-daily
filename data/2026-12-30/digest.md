# 2026-12-30 · AI 晨报

## 今日要点

- OpenBMB 开源 MiniCPM-o 5.5，基于 35B-A3B MoE，在实时全双工音视频交互中同时调用工具。
- 蚂蚁 inclusionAI 开源全双工语音模型 LLaDA3.0-Live；字节 Seed 发布可编程世界模型 SeedWorld 1.0 Preview。

## 🔥 头条

### OpenBMB 开源全双工全模态 agent 模型 MiniCPM-o 5.5

MiniCPM-o 5.5 基于 35B-A3B MoE 架构，在持续处理实时视频和音频流的同时说话、推理并执行工具调用，权重和代码以 Apache License 2.0 发布。官方称端侧优化把内存占用降低 82%，可在 M4 iPad 上本地实时全双工交互。想做能边听边看边操作的语音助手，可以直接拿它做基座。

来源：[Hugging Face Trending Models](https://huggingface.co/openbmb/MiniCPM-o-5_5)　`模型` `开源` `多模态`

### 蚂蚁 inclusionAI 开源全双工语音模型 LLaDA3.0-Live

LLaDA3.0-Live 是面向中英文的开源全双工语音到语音模型，Thinker 采用 7.9B MoE 主干、每 token 激活 1.3B 参数，能处理停顿、附和与打断，并把搜索、电脑操作等任务交给后台 agent 执行。推理代码以 Apache 2.0 发布，适合做可打断、能委派任务的实时语音 agent。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.44721) · [Hugging Face Trending Models](https://huggingface.co/inclusionAI/LLaDA3.0-Live)　`语音` `开源` `Agent`

### 字节 Seed 发布可编程世界模型 SeedWorld 1.0 Preview

SeedWorld 生成带原生音频的逼真场景，并允许精确控制空间布局、物体运动、相机视角和事件逻辑；官方称在五个公开基准上超过此前最佳公开结果。目前只对受邀企业伙伴开放，可加入等候名单，暂时还不能直接用于开发。

来源：[ByteDance Seed](https://seed.bytedance.com/en/blog/world-model-seedworld-launch)　`模型` `视频` `多模态`

## 🧠 模型

### Simeron 开放 Marlin-4B：2.6 GB 的循环 KV 小模型

Marlin-4B 基于 Qwen3.5-4B 训练，4-bit 体积 2.6 GB、256K 上下文，作者自测六项考试平均 66.0%，在 Apple M4 Max 上 114.9 tok/s，以 Apache-2.0 发布。它可用 Ollama、llama.cpp 或 vLLM 直接跑，适合想在笔记本上本地部署小模型的开发者，成绩均为作者自报。

来源：[GitHub](https://github.com/simeronAI/marlin) · [HN 讨论](https://news.ycombinator.com/item?id=51105330)　`模型` `开源` `推理`

### Meta 开源音乐分轨模型 Stem Fission

Stem Fission 把一首歌拆成人声、贝斯、鼓和其他乐器，Meta 称发布时达到最优水平，人类听感评分与真实分轨相当。代码和权重以 MIT 许可发布，pip 安装后一条命令即可处理音频，适合做音乐编辑、卡拉 OK 等应用。

来源：[Hugging Face Trending Models](https://huggingface.co/facebook/stem-fission)　`语音` `开源` `模型`

### Semantic Router Labs 发布判断模型 MOBIUS-1 Flash

MOBIUS-1 Flash 是循环 Transformer，中间层重复运行，接收文本、图片、视频或 PDF，给出答案和置信度；作者自测在 Decision Bench 上得分 93.1%，一次请求最多可问 4,096 个问题。INT4 版本 6.4 GiB，12 GB 显卡即可运行，适合做批量分类、抽取和校验。

来源：[Hugging Face Trending Models](https://huggingface.co/vllm-sr/mobius-1-flash)　`模型` `开源` `多模态`

## 📄 论文

### 论文：麻省理工的 SpeedCUA 用 4B 执行器加 27B 监督者做实时电脑操作

SpeedCUA 让 4B 执行器负责 GUI 和编码动作，27B 监督者提供计划、纠错并接手难题，两者用协作式自博弈强化学习训练。作者称在 OSWorld-Verified 和 OSWorld 2.0 上达到同规模专用模型最优，且完成任务明显更快，为降低电脑操作 agent 延迟提供了大小模型分工的思路。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.41976)　`论文` `Agent`

### 论文：ReDAPT 把训练好的模型改造成循环深度模型

ReDAPT 先用 SFT 让已完成后训练的 Transformer 适应中间层三次循环，再用在线蒸馏提升推理，作者在 Qwen3、OLMo 3、Ministral 3 的六个模型上验证。六个模型在竞赛数学上平均提升 13.4 个百分点、代码生成提升 19.3 分，说明不必从头训练也能给现有模型加推理深度。

来源：[Hugging Face Daily Papers](https://huggingface.co/papers/2612.44397)　`论文` `推理` `训练`

## 🛠 开源与工具

### Kanti Tiny：254 KB 的开源单片机英文 TTS

Kanti Tiny 是能放进单片机的开源英文神经语音，含引擎共 254 KB，输出 24 kHz，代码和权重以 Apache-2.0 发布，可用于商业产品。更大的 Kanti Small 可在网页试听，开放权重将在几天内发布，适合给固件和 IoT 设备加离线语音。

来源：[kantiai.com](https://kantiai.com/)　`语音` `开源` `工具`
