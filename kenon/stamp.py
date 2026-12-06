# 公開する直前に実行：右下の「更新」日時を、いまの日本時間（分まで）に書きかえます
import re, datetime, os
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'index.html')
now = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y/%m/%d %H:%M')
s = open(p, encoding='utf-8').read()
s, n = re.subn(r'<div id="ver">[^<]*</div>', '<div id="ver">更新 %s</div>' % now, s, count=1)
assert n == 1
open(p, 'w', encoding='utf-8').write(s)
print('UPDATED', now)
