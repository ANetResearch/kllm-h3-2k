# MiniMax H3 原生 2K 视频生成说明

页面：https://anetresearch.github.io/kllm-h3-2k/

说明 kLLM 上 MiniMax H3 的 2K 输出（2560×1440 / 1440×2560）如何生成、与超分放大的区别、实测计算量与样片。样片位于 ANetResearch/ANet-Entertainment 的 kllm-rc41-gpu 与 kllm-rc4-runs 发布中。

- `source/autodl-copy.md`：服务详情页文案（Markdown）
- `source/autodl-desc.txt`：一行简介
- `source/build.py`：页面生成脚本（`python3 source/build.py <站点目录>`，站点目录需含 autodl-copy.md 与 autodl-desc.txt）
