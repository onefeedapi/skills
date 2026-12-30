"""Build an offline, searchable skill picker using only the Python standard library."""
from pathlib import Path
from html import escape
from find_skill import index

root = Path(__file__).resolve().parent
cards = []
for name, description in index(root):
    label = escape(name)
    cmd = 'npx skills add onefeedapi/skills --skill ' + label
    cards.append(f'<article><h2>{label}</h2><p>{escape(description)}</p>'
                 f'<a href="https://github.com/onefeedapi/skills/blob/main/skills/{label}/SKILL.md">Review instructions · 查看内容</a>'
                 f'<input readonly aria-label="Install {label}" value="{cmd}" onclick="this.select()"></article>')
page = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>OneFeedAPI · Choose a skill</title>
<style>body{font:16px/1.55 system-ui;max-width:840px;margin:auto;padding:1rem;color:#143036;background:#f4f9f8}article{background:white;border:1px solid #cdd;border-radius:1rem;padding:1rem;margin:1rem 0}h2{font-size:1.14rem;margin:0}a{color:#00675b}input{display:block;width:100%;box-sizing:border-box;font-size:1rem;padding:.7rem;border:1px solid #799;margin-top:.7rem;border-radius:.5rem}header{position:sticky;top:0;background:#f4f9f8;padding:.5rem 0}</style>
<h1>Find one skill · 按任务查找</h1>
<p>Filter locally. Review the instructions, then copy the command to install in your project. No command runs here. For a first test, ask your agent to use saved examples only, with no network requests.</p>
<p>输入平台或任务，点击命令全选复制。安装前先确认内容。首次试用请指定只用已有样例，不发请求。</p>
<header><input type="search" aria-label="Search" placeholder="视频号 / Xingtu / 蒲公英 / RedNote"><output aria-live="polite"></output></header>
""" + ''.join(cards) + r"""
<script>
const search=document.querySelector('input[type=search]');
function filter(){
 const terms=search.value.toLowerCase().trim().split(/\s+/);
 let count=0;
 document.querySelectorAll('article').forEach(item=>{
   item.hidden=!terms.every(term=>item.textContent.toLowerCase().includes(term));
   if(!item.hidden)count++;
 });
 document.querySelector('output').textContent=count+' matches · 匹配';
}
search.oninput=filter;filter();
</script></html>"""
(root / 'choose.html').write_text(page,encoding='utf8')
