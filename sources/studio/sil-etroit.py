import json
EAR='M104 48C109 34 109 18 102 3C119 11 129 25 131 41'
BACK='C160 58 177 94 177 136C177 172 172 202 181 228'
NECK='C85 184 104 166 116 149'
UND='C100 143 110 143 113 141'
MUZ='C74 153 77 147 88 145'
LIP='C42 134 41 137 42 145C43 151 47 154 53 154C55 160 61 161 66 158'
FRONT='C94 53 90 63 84 75C76 93 65 106 51 119'
BODY=EAR+BACK+'H85'+NECK+'C138 145 150 124 142 97C142 121 131 137 113 141C105 143 98 143 88 145C77 147 74 153 66 158C61 161 55 160 53 154C47 154 43 151 42 145C40 134 43 127 51 119C65 106 76 93 84 75C90 63 94 53 104 48Z'
MANE='M139 33C182 42 208 88 209 142C209 172 205 192 212 214C204 215 197 217 191 220C185 196 190 172 189 144C187 100 170 66 143 46C142 42 141 37 139 33Z'
BASE='M87 236H195C203 236 203 248 195 248C193 262 200 270 212 274C216 276 216 280 216 284V304H66V284C66 280 66 276 70 274C82 270 89 262 87 248C79 248 79 236 87 236Z'
EYE='M88 85C93 78 101 76 109 79C106 88 95 92 88 85Z'
NAS='M52 131C58 133 59 140 53 145C51 140 51 135 52 131Z'
SH=[('#aeb7c4','M116 149C104 166 85 184 85 228H103C105 196 134 178 146 134C140 143 130 147 116 149Z'),
('#d3dae3','M131 41C160 58 177 94 177 136C177 172 172 202 181 228H163C156 200 163 170 162 138C161 98 148 62 131 41Z'),
('#c2cad5','M196 78C205 98 209 120 209 142C209 172 205 192 212 214L202 216C196 194 200 170 199 144C198 120 200 98 196 78Z'),
('#c2cad5','M102 3C119 11 129 25 131 41L117 45C118 30 113 15 102 3Z'),
('#d3dae3','M113 141C105 143 98 143 88 145C77 147 74 153 66 158C72 147 78 139 92 136C101 134 109 135 113 141Z'),
('#c2cad5','M160 248H195C193 262 200 270 212 274C216 276 216 280 216 284V304H172V284C172 278 171 275 168 273C160 268 159 260 160 248Z'),
('#aeb7c4','M87 248H195C195 251 195 253 195.500 255C160 259 122 259 86.500 255C87 253 87 251 87 248Z')]
FULL=f'<path d="{BODY}{MANE}{BASE}" fill="#fbfcfe"/>'+''.join(f'<path d="{d}" fill="{c}"/>' for c,d in SH)+f'<path d="{EYE}{NAS}" fill="#0b0c10"/>'
P=[[1,'le socle','M70 274C66 276 66 280 66 284V304H216V284C216 280 216 276 212 274'],[2,'le pied gauche','M70 274C82 270 89 262 87 248'],[3,'le pied droit','M212 274C200 270 193 262 195 248'],[4,'la collerette','M87 248C79 248 79 236 87 236H195C203 236 203 248 195 248Z'],[5,'le poitrail','M181 228H85C85 184 104 166 116 149'],[6,'la mâchoire','M116 149C138 145 150 124 142 97C142 121 131 137 113 141C105 143 98 143 88 145C77 147 74 153 66 158'],[8,'la bouche','M66 158C61 161 55 160 53 154C47 154 43 151 42 145C40 134 43 127 51 119'],[10,'le front','M51 119C65 106 76 93 84 75C90 63 94 53 104 48'],[12,"l'oreille",EAR],[14,"l'encolure",'M131 41'+BACK],[16,'le haut de la crinière','M143 46C142 42 141 37 139 33C182 42 208 88 209 142'],[18,'le bas de la crinière','M209 142C209 172 205 192 212 214C204 215 197 217 191 220C185 196 190 172 189 144C187 100 170 66 143 46'],[20,"l'œil et le naseau",EYE+NAS],[22,"l'ombre",'M103 228C105 196 134 178 146 134']]
O=BODY+MANE+BASE
if __name__=='__main__':
    J=lambda x:json.dumps(x,ensure_ascii=False,separators=(',',':'))
    p=open('studio/plan.js').read();i=p.index('const CVP=');j=p.index('const cvS=');p=p[:i]+'const CVP='+J(P)+';\nconst CVO='+J(O)+',CVF='+J(FULL)+';\n'+p[j:]
    i=p.index('<path pathLength="1" d="M126');j=p.index('</g>',i)
    p=p[:i]+'<path pathLength="1" d="M141 -10V318M30 228H246M30 274H246M60 34H246"/>'+''.join(f'<circle pathLength="1" cx="{a}" cy="{b}" r="{c}"/>' for a,b,c in[(106,106,36),(59,143,17),(126,118,84),(72,259,15),(210,259,15)])+p[j:]
    i=p.index('<path d="M216 34V192');j=p.index('</g></g>',i)
    p=p[:i]+'<path d="M240 34V228M236.500 40L240 34L243.500 40M236.500 222L240 228L243.500 222M240 236V304M236.500 242L240 236L243.500 242M236.500 298L240 304L243.500 298M106 106L131 80M59 143L46 154" fill="none"/><text x="245" y="136" transform="rotate(90 245 136)">194</text><text x="245" y="270" transform="rotate(90 245 270)">68</text><text x="124" y="102">R36</text><text class="r2" x="32" y="170">R17</text><text x="216" y="46">R84</text>'+p[j:]
    for a,b in [('viewBox="0 -14 240 332"','viewBox="0 -14 260 336"'),('y=312-s.u*304','y=310-s.u*316'),('rotate(.7 126 160)','rotate(.7 141 160)'),('i>10','i>11'),('s.k>10','s.k>11')]:
        assert p.count(a)==1,(a,p.count(a));p=p.replace(a,b)
    open('studio/plan.js','w').write(p)
    q=open('studio/plan.py').read();q=q.replace("right:-10px;bottom:58px","right:-14px;bottom:58px")
    import re
    a='#list .home{background:%s,radial-gradient(80%% 90%% at 80%% 45%%,#1d2c55,transparent 75%%),#111217}';assert a in q
    CB="content:\"\";position:absolute;inset:0;z-index:-2;pointer-events:none;-webkit-mask:conic-gradient(#000 25%%,transparent 0 50%%,#000 0 75%%,transparent 0) 100%% 0/104px 104px;mask:conic-gradient(#000 25%%,transparent 0 50%%,#000 0 75%%,transparent 0) 100%% 0/104px 104px;background:linear-gradient(222deg,#565c69,#2a2d36 42%%,transparent 78%%)"
    q=q.replace(a,'#list .home{background:#111217}.home::before,#intro.pl0::before,#cvo::before{'+CB+'}#list .home::after{content:"";position:absolute;inset:auto 0 0;height:36%%;z-index:-1;background:linear-gradient(transparent,#111217);pointer-events:none}')
    q=q.replace('background:%s,#111217!important','background:#111217!important;isolation:isolate').replace('z-index:25;background:%s,#111217','z-index:25;isolation:isolate;background:#111217').replace('%(G,G,G)','%()')
    open('studio/plan.py','w').write(q)
