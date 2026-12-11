S="C:/Users/srspo/AppData/Local/Temp/claude/s/357380068831/scratchpad"; E="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
k=0; for u in "#3" "#13" "#14" "#2"; do k=$((k+1)); "$E" --headless=new --disable-gpu --user-data-dir="$S/edge" --window-size=1366,860 --virtual-time-budget=8000 --screenshot="$S/c$k.png" "file:///C:/Users/srspo/software-engineering/study-material/module1.html$u" >/dev/null 2>&1; done
python -c "
from PIL import Image
S=r'$S'
sh=Image.new('RGB',(1366,860),'red')
for k in range(4): sh.paste(Image.open(f'{S}/c{k+1}.png').convert('RGB').resize((683,430)),((k%2)*683,(k//2)*430))
sh.save(S+'/cshots.png')
"
