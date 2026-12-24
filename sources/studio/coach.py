h=open('studio/app.html').read()
i=h.index("const kavi=(m='ok',c='')=>");j=h.index("\n",i)
h=h[:i]+"""const kavi=(m='ok',c='')=>`<svg class="kv0 kch ${c}" viewBox="0 0 48 48" aria-hidden="true"><circle class="kb" cx="24" cy="24" r="22.500" fill="#0c3a3e" stroke="var(--co)" stroke-width="2"/><use href="#aK" x="11" y="4" width="26" height="38"/>${m=='yes'?'<circle cx="39" cy="39" r="8" fill="#0b6b50" stroke="#fff" stroke-width="1.500"/><path d="M35.300 39.200l2.700 2.700 4.800-5.300" fill="none" stroke="#fff" stroke-width="2.200" stroke-linecap="round" stroke-linejoin="round"/>':m=='oups'?'<circle cx="39" cy="39" r="8" fill="#c22a1c" stroke="#fff" stroke-width="1.500"/><path d="M39 34.800v4.600M39 42.800v.1" stroke="#fff" stroke-width="2.400" stroke-linecap="round"/>':''}</svg>`;"""+h[j:]
a='un coach dessiné';assert h.count(a)==1;h=h.replace(a,'un coach')
i=h.index("</style>\n<svg width")
h=h[:i]+"#list:has(.home) .kch .kb{fill:#1b1e27}body:has(#list:not([hidden]) .home) #dw .kch .kb{fill:#1b1e27}\n"+h[i:]
open('studio/app.html','w').write(h)
