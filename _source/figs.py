import pymupdf,sys,re
b=pymupdf.open("26338727.pdf")
ranges=[(45,117),(162,253),(255,315),(378,400),(443,495),(497,552),(554,570),(633,643),(734,756),(808,847)]
done=[]
for a,z in ranges:
  for i in range(a-1,z):
    p=b[i]; W,H=p.rect.width,p.rect.height
    d=p.get_text("dict")["blocks"]
    caps=[]; body=[]
    for bl in d:
        if bl["type"]!=0: continue
        spans=[s for l in bl["lines"] for s in l["spans"]]
        t=" ".join(s["text"] for s in spans).strip()
        m=re.match(r"(FIGURE)(\d+\.\d+)",re.sub(r"\s","",t))
        if m: caps.append((m.group(2),pymupdf.Rect(bl["bbox"])))
        r=pymupdf.Rect(bl["bbox"])
        # body paragraph: wide, multi-line, long
        if r.width>250 and spans[0]["font"].startswith("Impressum") and max(s["size"] for s in spans)>=8.3: body.append(r)
    gfx=[pymupdf.Rect(x["rect"]) for x in p.get_drawings()]+[pymupdf.Rect(x["bbox"]) for x in p.get_image_info()]
    gfx=[g for g in gfx if g.y0>45 and g.y1<H-20 and g.width<W*0.95]
    caps.sort(key=lambda c:c[1].y0)
    for k,(num,c) in enumerate(caps):
        limit=caps[k+1][1].y0-6 if k+1<len(caps) else H-28
        for r in body:
            if r.y0>c.y1+25: limit=min(limit,r.y0-4)
        inside=[g for g in gfx if g.y0>=c.y0-6 and g.y0<limit and (g.width>3 or g.height>3)]
        region=pymupdf.Rect(c)
        for g in inside: region|=g
        for bl in d:
            r=pymupdf.Rect(bl["bbox"])
            if r.y0>=c.y0-3 and r.y1<=limit+2: region|=r
        region=(region+(-6,-4,6,6))&p.rect
        p.get_pixmap(clip=region,dpi=150).save(f"study-material/img/fig{num.replace('.','_')}.png")
        done.append((num,i+1,round(region.width),round(region.height)))
print(len(done))
print(done)
