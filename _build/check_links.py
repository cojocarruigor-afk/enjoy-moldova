# Broken local links/images in the built site. Usage: python -I _build/check_links.py .
import os, re, sys
root = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '.')
pages, broken = 0, []
for dp, dirs, fs in os.walk(root):
    dirs[:] = [d for d in dirs if d not in ('_build', '.git')]
    for f in fs:
        if not f.endswith('.html'): continue
        pages += 1; p = os.path.join(dp, f); t = open(p, encoding='utf8').read()
        refs = re.findall(r'(?:href|src)="(/[^"#?]*)', t) + [u for s in re.findall(r'srcset="([^"]+)"', t) for u in re.findall(r'(/[^\s,]+)', s)]
        for r in refs:
            if r.startswith('//'): continue
            q = os.path.join(root, r.lstrip('/'))
            if not (os.path.exists(q) or os.path.exists(os.path.join(q, 'index.html'))):
                broken.append((os.path.relpath(p, root), r))
print('pages', pages, '| broken local refs', len(broken), broken[:20])
