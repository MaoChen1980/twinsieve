import re, sys, html

src, dst = sys.argv[1], sys.argv[2]
with open(src, encoding='utf-8', errors='replace') as f:
    s = f.read()

# drop script/style
s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
# math alttext -> keep readable form
s = re.sub(r'(?is)<math[^>]*alttext="([^"]*)"[^>]*>.*?</math>', lambda m: ' $' + html.unescape(m.group(1)) + '$ ', s)
s = re.sub(r'(?is)<math[^>]*>.*?</math>', ' ', s)
# block-level tags to newlines
s = re.sub(r'(?is)</?(p|div|br|tr|li|h1|h2|h3|h4|h5|h6|section|table|thead|tbody)[^>]*>', '\n', s)
s = re.sub(r'(?is)</t[dh]>', ' | ', s)
# strip remaining tags
s = re.sub(r'(?s)<[^>]+>', '', s)
s = html.unescape(s)
s = re.sub(r'[ \t]+', ' ', s)
s = re.sub(r'\n\s*\n+', '\n', s)

with open(dst, 'w', encoding='utf-8') as f:
    f.write(s)
print('lines:', s.count('\n') + 1, 'chars:', len(s))
