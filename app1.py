from pathlib import Path

p = Path("D:/Projects/python/ActAs/promptforge_library.html")
s = p.read_text(encoding="utf-8")

s = s.replace(
'<select class="field" id="platformFilter"><option value="">Any AI platform</option><option>ChatGPT</option><option>Claude</option><option>Cursor</option><option>GitHub Copilot</option><option>Any platform</option></select>',
'<select class="field" id="platformFilter"><option value="">Copy format: platform-neutral</option><option>ChatGPT</option><option>Claude</option><option>Cursor</option><option>GitHub Copilot</option></select>'
)

s = s.replace(
"const q=$('search').value.trim().toLowerCase(),cat=$('categoryFilter').value,platform=$('platformFilter').value,sort=$('sort').value;",
"const q=$('search').value.trim().toLowerCase(),cat=$('categoryFilter').value,sort=$('sort').value;"
)
s = s.replace(
"return (!q||hay.includes(q))&&(!cat||p.category===cat)&&(!platform||platform==='Any platform'||true)&&(currentView!=='favorites'||favorites.has(p.id))&&(currentView==='all'||currentView==='favorites'||p.category===currentView);",
"return (!q||hay.includes(q))&&(!cat||p.category===cat)&&(currentView!=='favorites'||favorites.has(p.id))&&(currentView==='all'||currentView==='favorites'||p.category===currentView);"
)
s = s.replace(
"async function copyPrompt(id){const p=prompts.find(x=>x.id===id);if(!p)return;try{await navigator.clipboard.writeText(p.prompt);toast('Prompt copied to clipboard');}",
"""function platformPrompt(p){
 const platform=$('platformFilter').value;
 if(!platform)return p.prompt;
 const guidance={
  'ChatGPT':'Platform note: Use ChatGPT. If working with project files, inspect the files available in the conversation or workspace before making claims. Keep the response structured and distinguish verified work from suggestions.',
  'Claude':'Platform note: Use Claude. For large codebases, inspect relevant files and dependencies first, reason across the project context, and make focused changes with verification.',
  'Cursor':'Platform note: Use Cursor as an IDE coding agent. Inspect the repository and relevant files first, make minimal targeted edits, preserve project conventions, run available checks, and summarize changed files.',
  'GitHub Copilot':'Platform note: Use GitHub Copilot in the current repository. Follow repository instructions, inspect related code and tests, make focused changes, and run relevant validation before reporting completion.'
 };
 return p.prompt+'\\\\n\\\\n## Target platform instructions\\\\n'+guidance[platform];
}
async function copyPrompt(id){const p=prompts.find(x=>x.id===id);if(!p)return;const textToCopy=platformPrompt(p);try{await navigator.clipboard.writeText(textToCopy);toast('Prompt copied for '+($('platformFilter').value||'any platform'));}"""
)
s = s.replace(
"$('viewPrompt').textContent=p.prompt;",
"$('viewPrompt').textContent=platformPrompt(p);"
)
s = s.replace(
"$('platformFilter').value='';$('sort').value='az';",
"$('platformFilter').value='';$('sort').value='az';"
)

p.write_text(s, encoding="utf-8")
print(f"Updated platform-specific copy guidance. File verified: {p.exists()} ({p.stat().st_size:,} bytes).")
