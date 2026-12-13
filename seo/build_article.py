"""Build an article page from the template.
Usage: python3 seo/build_article.py slug "Title" "Meta description" body.html
body.html holds the HTML that goes inside <main> after the header lines (h1 etc. included)."""
import sys, re, json, datetime
slug, title, desc, bodyf = sys.argv[1:5]
t = open('tell-me-about-yourself.html').read()
head = t[:t.index('<main>')]
foot = t[t.index('</main>'):]
head = re.sub(r'<title>.*?</title>', f'<title>{title} | ZeroUp</title>', head, flags=re.S)
head = re.sub(r'(<meta name="description" content=")[^"]*', r'\g<1>'+desc.replace('\\','\\\\'), head)
head = re.sub(r'(<link rel="canonical" href=")[^"]*', rf'\g<1>https://zeroup.co.za/{slug}', head)
head = re.sub(r'(<meta property="og:title" content=")[^"]*', r'\g<1>'+title.replace('\\','\\\\')+' | ZeroUp', head)
head = re.sub(r'(<meta property="og:description" content=")[^"]*', r'\g<1>'+desc.replace('\\','\\\\'), head)
head = re.sub(r'(<meta property="og:url" content=")[^"]*', rf'\g<1>https://zeroup.co.za/{slug}', head)
today = datetime.date.today().isoformat()
ld = {"@context":"https://schema.org","@type":"Article","headline":title,"description":desc,
      "datePublished":today,"dateModified":today,"author":{"@type":"Organization","name":"ZeroUp"},
      "publisher":{"@type":"Organization","name":"ZeroUp","logo":{"@type":"ImageObject","url":"https://zeroup.co.za/logo.png"}},
      "mainEntityOfPage":f"https://zeroup.co.za/{slug}","image":"https://zeroup.co.za/og-image.png"}
head = re.sub(r'<script type="application/ld\+json">.*?</script>', '<script type="application/ld+json">'+json.dumps(ld, ensure_ascii=False)+'</script>', head, count=1, flags=re.S)
open(f'{slug}.html','w').write(head + '<main>\n' + open(bodyf).read() + '\n' + foot)
# sitemap
sm = open('sitemap.xml').read()
if f'/{slug}<' not in sm:
    sm = sm.replace('</urlset>', f'  <url><loc>https://zeroup.co.za/{slug}</loc><lastmod>{today}</lastmod></url>\n</urlset>')
    open('sitemap.xml','w').write(sm)
print('built', slug)
