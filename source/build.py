#!/usr/bin/env python3
"""build.py SITE_DIR: writes SITE_DIR/index.html for the native 2K explanation page."""
import html, sys, os
S = sys.argv[1]
copy_md = open(os.path.join(S, "autodl-copy.md"), encoding="utf-8").read().rstrip()
desc = open(os.path.join(S, "autodl-desc.txt"), encoding="utf-8").read().strip()
R = "https://github.com/ANetResearch/ANet-Entertainment/releases"
VIDEOS = [
    ("竖屏 1440×2560", f"{R}/download/kllm-rc41-gpu/rc41gpu-a58-portrait-s42-04.mp4", "assets/poster-2kp.webp", "portrait",
     ["15 秒，362 帧，24 fps，带音轨", "RTX 5090 32 GB，生成 1,756 s", "种子 42，文件 100.0 MB"]),
    ("横屏 2560×1440", f"{R}/download/kllm-rc41-gpu/rc41gpu-a58-landscape-s42-05.mp4", "assets/poster-2kl.webp", "landscape",
     ["15 秒，362 帧，24 fps，带音轨", "RTX 5090 32 GB，生成 1,761 s", "种子 42，文件 87.7 MB"]),
    ("竖屏 1440×2560（另一种子）", f"{R}/download/kllm-rc4-runs/rc4-a58-portrait-s20261126-02.mp4", "assets/poster-2kp-s2.webp", "portrait",
     ["15 秒，362 帧，24 fps，带音轨", "RTX 4080 32 GB，生成 3,627 s", "种子 20261126，文件 90.7 MB"]),
]
CROPS = [
    ("assets/crop-1.webp", "横屏第 3 秒：人物、发丝与发簪", 640),
    ("assets/crop-2.webp", "横屏第 9 秒：面部、睫毛与刘海", 640),
    ("assets/crop-3.webp", "横屏第 9 秒：灯芯绒与呢料袖口", 640),
    ("assets/crop-4.webp", "竖屏第 7 秒：竹屋、竹匾与辣椒串", 560),
    ("assets/crop-5.webp", "竖屏第 7 秒：人物与木轮车", 560),
    ("assets/crop-6.webp", "竖屏第 7 秒：车轮辐条与湿地倒影", 560),
]
TIMES = [  # GPU, 768p, 1080p, 2K, ratio
    ("RTX 5090 32 GB", "275 s", "761 s", "1,756–1,761 s", "6.4 倍"),
    ("RTX PRO 6000 Blackwell 96 GB", "245 s", "646–651 s", "1,441–1,451 s", "5.9 倍"),
    ("RTX PRO 5000 Blackwell 72 GB", "426–431 s", "1,151 s", "2,591–2,606 s", "6.1 倍"),
]
e = html.escape

def video_card(t, url, poster, orient, lines):
    li = "".join(f"<li>{e(x)}</li>" for x in lines)
    return (f'<figure class="vid {orient}"><video controls preload="none" playsinline poster="{poster}">'
            f'<source src="{url}" type="video/mp4"></video><figcaption><b>{e(t)}</b><ul>{li}</ul>'
            f'<a href="{url}">下载原片</a></figcaption></figure>')

rows = "".join(f"<tr><td>{e(g)}</td><td>{a}</td><td>{b}</td><td>{c}</td><td><b>{r}</b></td></tr>" for g, a, b, c, r in TIMES)
vids = "".join(video_card(*v) for v in VIDEOS)
crops = "".join(f'<figure class="crop"><a href="{p}" title="按原始尺寸查看"><img src="{p}" width="{w}" height="{w}" loading="lazy" alt="{e(c)}"></a><figcaption>{e(c)}</figcaption></figure>' for p, c, w in CROPS)

page = f"""<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>原生 2K 视频生成说明 · kLLM MiniMax H3</title>
<link rel="icon" href="data:,">
<style>
:root{{--ink:#1d2330;--ink2:#4a5263;--ink3:#6b7385;--line:#dde1e8;--bg:#f6f7f9;--card:#fff;--acc:#1f4fa8;--acc2:#e9eef8}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.75 -apple-system,"PingFang SC","Hiragino Sans GB","Microsoft YaHei","Noto Sans CJK SC",sans-serif}}
header{{background:#141a26;color:#e8ecf3;padding:44px 24px 36px}}
.wrap{{max-width:1120px;margin:0 auto;padding:0 24px}}
header .wrap{{padding:0}}
.eyebrow{{font-size:13px;letter-spacing:.08em;color:#9fb0cc}}
h1{{margin:8px 0 10px;font-size:32px;font-weight:600;letter-spacing:.02em}}
header p{{margin:0;color:#b8c2d4;max-width:820px}}
.tiles{{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:26px}}
.tile{{background:#1d2535;border:1px solid #2b3549;border-radius:6px;padding:14px 16px}}
.tile .k{{font-size:12px;color:#8e9bb3}}.tile .v{{font-size:19px;font-weight:600;margin-top:2px;color:#f1f4f9}}
nav{{position:sticky;top:0;z-index:5;background:rgba(255,255,255,.96);border-bottom:1px solid var(--line)}}
nav .wrap{{display:flex;gap:22px;overflow-x:auto;white-space:nowrap;padding-top:10px;padding-bottom:10px;font-size:14px}}
nav a{{color:var(--ink2);text-decoration:none}}nav a:hover{{color:var(--acc)}}
section{{padding:38px 0 8px}}
h2{{font-size:22px;font-weight:600;margin:0 0 14px;padding-left:12px;border-left:4px solid var(--acc)}}
h3{{font-size:16px;margin:22px 0 8px}}
p{{margin:0 0 12px}}
.lead{{font-size:16px;color:var(--ink)}}
.note{{color:var(--ink3);font-size:13px}}
.box{{background:var(--card);border:1px solid var(--line);border-radius:8px;padding:20px 22px}}
.key{{background:var(--acc2);border:1px solid #cfdaf0;border-radius:8px;padding:16px 20px;margin:16px 0}}
table{{width:100%;border-collapse:collapse;background:var(--card);border:1px solid var(--line);font-size:14px}}
th,td{{border-bottom:1px solid var(--line);padding:10px 12px;text-align:left;vertical-align:top}}
th{{background:#eef1f5;font-weight:600;color:var(--ink2)}}
td:first-child{{color:var(--ink2);white-space:nowrap}}
.cmp td:nth-child(2){{background:#f3f7ff}}
.vids{{display:grid;grid-template-columns:1fr 1.78fr 1fr;gap:16px;align-items:start}}
.vid{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:8px;overflow:hidden}}
.vid video{{display:block;width:100%;background:#000}}
.vid.portrait video{{aspect-ratio:9/16}}.vid.landscape video{{aspect-ratio:16/9}}
.vid figcaption{{padding:10px 14px 12px;font-size:13px;color:var(--ink2)}}
.vid figcaption b{{color:var(--ink);font-size:14px}}
.vid ul{{margin:4px 0 6px;padding-left:18px}}
.vid a{{color:var(--acc);text-decoration:none}}
.ladder{{margin:0}}.ladder img{{display:block;width:100%;height:auto;border-radius:6px;border:1px solid var(--line)}}
.ladder .labels{{display:grid;grid-template-columns:571fr 567fr 563fr;gap:0;text-align:center;font-size:13px;color:var(--ink2);margin-top:6px}}
.crops{{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:16px}}
.crop{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:8px;padding:10px}}
.crop img{{display:block;width:100%;height:auto;image-rendering:auto}}
.crop figcaption{{font-size:13px;color:var(--ink2);margin-top:6px}}
pre{{white-space:pre-wrap;word-break:break-word;background:#fbfbfc;border:1px solid var(--line);border-radius:8px;padding:16px 18px;font:13.5px/1.7 ui-monospace,SFMono-Regular,Menlo,Consolas,"Noto Sans Mono CJK SC",monospace;max-height:560px;overflow:auto}}
.copyrow{{display:flex;justify-content:space-between;align-items:center;margin:14px 0 8px;gap:12px}}
button.copy{{border:1px solid var(--acc);background:var(--acc);color:#fff;border-radius:5px;padding:6px 14px;font-size:13px;cursor:pointer}}
button.copy.done{{background:#fff;color:var(--acc)}}
footer{{margin-top:40px;border-top:1px solid var(--line);padding:22px 0 40px;color:var(--ink3);font-size:13px}}
footer a{{color:var(--ink2)}}
@media (max-width:860px){{.tiles{{grid-template-columns:repeat(2,1fr)}}.vids{{grid-template-columns:1fr}}h1{{font-size:26px}}}}
</style></head><body>
<header><div class="wrap">
<div class="eyebrow">kLLM · MiniMax H3 · H3 极速生视频（2K）</div>
<h1>原生 2K 视频生成说明</h1>
<p>H3 极速生视频（2K）输出的每一帧，都由 MiniMax H3 视频大模型在 2K 全分辨率上扩散生成，解码后直接输出，不对小分辨率成片做放大。本页说明 2K 的生成方式、与超分放大的区别、实测计算量与样片，并给出可直接用于服务详情页的文案。</p>
<div class="tiles">
<div class="tile"><div class="k">输出分辨率</div><div class="v">2560×1440 / 1440×2560</div></div>
<div class="tile"><div class="k">每帧像素</div><div class="v">约 369 万</div></div>
<div class="tile"><div class="k">帧率与时长</div><div class="v">24 fps，最长 15 秒</div></div>
<div class="tile"><div class="k">引擎版本</div><div class="v">kLLM 0.2.9-rc.4.2</div></div>
</div></div></header>
<nav><div class="wrap">
<a href="#how">生成方式</a><a href="#vs">与超分的区别</a><a href="#cost">实测计算量</a><a href="#demo">2K 样片</a><a href="#ladder">同输入三种分辨率</a><a href="#crops">100% 裁切</a><a href="#naming">推荐表述</a><a href="#copy">详情页文案</a>
</div></nav>
<main class="wrap">

<section id="how"><h2>2K 是怎样生成的</h2>
<p class="lead">视频大模型生成画面的方式，是在给定尺寸的画布上从随机噪声出发，经过多步去噪逐渐得到清晰的画面。每一步，模型都根据提示词、参考图与参考音频，对整段视频的全部位置同时计算。</p>
<div class="key"><b>H3 极速生视频（2K）的最终去噪在 2K 的完整画布上进行</b>：竖屏 1440×2560、横屏 2560×1440，每帧约 369 万像素，15 秒共 362 帧，全部由模型计算。去噪结束后直接解码为 2K 视频输出，没有对成片做任何像素放大或超分处理。</div>
<p>因此，2K 画面中的发丝、织物纹理、木纹与水面细节，是模型在 2K 分辨率上生成的结果，而不是放大模型对小分辨率画面的推测。我们称之为<b>原生 2K</b>。</p>
<p class="note">对应 kLLM 工作流 A58（A05 系列的 1080p 与 2K 档），在 kLLM 0.2.9-rc.4.2 的社区版档位上运行，镜像 kllm-h3:0.2.9-rc.4.2。</p>
</section>

<section id="vs"><h2>原生 2K 与超分放大的区别</h2>
<table class="cmp"><thead><tr><th></th><th>原生 2K（本服务）</th><th>超分放大</th></tr></thead><tbody>
<tr><td>画面如何得到</td><td>视频大模型在 2K 全分辨率上完成扩散生成，解码后直接输出</td><td>先生成 720p、768p 等小分辨率视频，再由放大模型把每帧放大到 2K</td></tr>
<tr><td>细节来源</td><td>模型在生成时计算得出</td><td>放大模型依据已有像素推测；小分辨率画面中没有的内容无法补出</td></tr>
<tr><td>提示词与参考素材</td><td>在生成全程参与约束</td><td>只作用于小分辨率生成阶段，放大阶段不再参与</td></tr>
<tr><td>计算量</td><td>15 秒视频约为 768p 的 6 倍（见下节实测）</td><td>在原有生成之上增加较少的计算</td></tr>
<tr><td>同一种子换分辨率</td><td>构图随之变化，每个分辨率独立生成</td><td>构图与小分辨率版本一致</td></tr>
</tbody></table>
</section>

<section id="cost"><h2>实测计算量</h2>
<p>同一组输入（6 张参考图、3 段参考音频、同一提示词），15 秒视频，种子 42，单卡运行；时间为服务端记录的作业时间。</p>
<table><thead><tr><th>显卡</th><th>768p（768×1344）</th><th>1080p（1088×1920）</th><th>2K（1440×2560 / 2560×1440）</th><th>2K 与 768p 之比</th></tr></thead><tbody>{rows}</tbody></table>
<p class="note" style="margin-top:10px">2K 的像素数是 768p 的 3.6 倍，生成时间约为 6 倍：模型在每一步都要计算整段视频全部位置之间的关系，计算量随画面规模超线性增长。这是在 2K 分辨率上真实生成的代价；若只是对 768p 成片做超分放大，耗时只会小幅增加。测试引擎为 kLLM 0.2.9-rc.4.1，rc.4.2 只改动了服务启动与授权流程，生成部分相同。</p>
</section>

<section id="demo"><h2>2K 样片</h2>
<div class="vids">{vids}</div>
<p class="note" style="margin-top:12px">原片为 H.264 视频加 AAC 音轨，码率约 50 Mbit/s，单个文件 88 至 100 MB，在线播放需要一定带宽，也可下载原片观看。前两条为 kLLM 0.2.9-rc.4.1 的结果，第三条为 0.2.9-rc.4 开发构建的结果，均为同一组测试输入。</p>
</section>

<section id="ladder"><h2>同一输入，三种分辨率</h2>
<figure class="ladder"><img src="assets/ladder.webp" width="1883" height="1100" alt="同一输入在 768p、1080p、2K 下的第 7 秒画面" loading="lazy">
<div class="labels"><div>768p（768×1344）</div><div>1080p（1088×1920）</div><div>2K（1440×2560）</div></div></figure>
<p style="margin-top:14px">三条结果使用同一组输入与同一种子，均取第 7 秒，按相同高度并排显示。三者的构图并不相同：每个分辨率都由模型在各自的画布上独立生成。若 2K 是由小分辨率版本放大而来，三者的构图会完全一致。</p>
</section>

<section id="crops"><h2>2K 画面 100% 裁切</h2>
<p>以下画面从 2K 原片中按原始像素裁切（横屏 640×640，竖屏 560×560），未做任何缩放或锐化。页面中按栏宽显示，点击图片可按原始尺寸查看。</p>
<div class="crops">{crops}</div>
</section>

<section id="naming"><h2>推荐表述</h2>
<div class="box">
<p>对外统一称为<b>原生 2K</b>（英文 Native 2K）。需要补充说明时，使用“2K 全分辨率生成，非超分放大”。</p>
<p style="margin:0">避免使用“高清修复”“画质增强”“超清放大”一类的说法，这些说法容易被理解为对成片的后期放大。</p>
</div>
</section>

<section id="copy"><h2>服务详情页文案</h2>
<p>以下文案可直接粘贴到服务详情页（Markdown 格式）。</p>
<div class="copyrow"><b>简介（一行）</b><button class="copy" data-t="desc">复制</button></div>
<pre id="desc">{e(desc)}</pre>
<div class="copyrow"><b>详情（Markdown）</b><button class="copy" data-t="md">复制</button></div>
<pre id="md">{e(copy_md)}</pre>
</section>
</main>
<footer><div class="wrap">kLLM · ANet Research · 2026-12-09 · 样片位于 <a href="{R}/tag/kllm-rc41-gpu">kllm-rc41-gpu</a> 与 <a href="{R}/tag/kllm-rc4-runs">kllm-rc4-runs</a> 两个发布中。</div></footer>
<script>
document.querySelectorAll('button.copy').forEach(function(b){{b.addEventListener('click',function(){{
var t=document.getElementById(b.dataset.t).textContent;
var done=function(){{b.textContent='已复制';b.classList.add('done');setTimeout(function(){{b.textContent='复制';b.classList.remove('done')}},1800)}};
if(navigator.clipboard&&window.isSecureContext){{navigator.clipboard.writeText(t).then(done)}}else{{var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();document.execCommand('copy');a.remove();done()}}
}})}});
</script>
</body></html>
"""
open(os.path.join(S, "index.html"), "w", encoding="utf-8").write(page)
print("index.html", len(page.encode()), "bytes")
