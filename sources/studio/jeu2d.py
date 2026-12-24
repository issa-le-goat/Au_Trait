import re
exec(open('studio/sil-etroit.py').read().split("if __name__")[0])
def sx(d,kx,ky,ox,oy):
    out=[]
    for m in re.finditer(r'([MCLHVZ])([^MCLHVZ]*)',d):
        c,a=m.groups();n=[float(v) for v in re.findall(r'-?[\d.]+',a)]
        n=[v*kx+ox for v in n] if c=='H' else [v*ky+oy for v in n] if c=='V' else [v*kx+ox if i%2==0 else v*ky+oy for i,v in enumerate(n)]
        out.append(c+' '.join(f'{v:.2f}'.rstrip('0').rstrip('.') for v in n))
    return ''.join(out)
rr=lambda x,y,w,h:(lambda r:f'M{x+r} {y}H{x+w-r}A{r} {r} 0 0 1 {x+w-r} {y+h}H{x+r}A{r} {r} 0 0 1 {x+r} {y}Z')(round(h/2,2))
ci=lambda x,y,r:f'M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z'
# ---- pieces de l'echiquier (45 x 45)
SOC=['M14.200 34.200H30.800C31.500 36 34.300 36.500 34.900 38.500H10.100C10.700 36.500 13.500 36 14.200 34.200Z',rr(8.300,38.200,28.400,3.600),rr(12.300,31.600,20.400,3)]
def H(d,c0,kx=1.2,ky=1.17,y=22.2):return sx(d,kx,ky,22.5*(1-kx),y-c0*ky)
ST0=lambda a,b:f'M{22.5-a} 24H{22.5+a}L{22.5+b} 31.600H{22.5-b}Z'
COL=rr(12.800,21.800,19.400,3)
S45=dict(
P=['M19.300 24H25.700L27 33H18Z','M16.300 33H28.700C29.500 35.200 32.300 36.200 32.800 38.500H12.200C12.700 36.200 15.500 35.200 16.300 33Z',rr(10.500,38.200,24,3.600),rr(15.400,31.200,14.200,2.800),rr(14.800,22.300,15.400,2.900),ci(22.500,15.800,6.900)],
R=[ST0(6.300,7.200)]+SOC+[COL,H('M12.300 6.500H16.900V9.700H20.200V6.500H24.800V9.700H28.100V6.500H32.700V13.800L30.800 16.600H14.200L12.300 13.800Z',16.6,1.18,1.3)],
B=[ST0(4.500,6.300)]+SOC+[COL,H('M22.500 7.700C27.200 10.500 30.200 14 29.300 17.300L27.700 19.500H17.300L15.700 17.300C14.800 14 17.800 10.500 22.500 7.700Z',19.5,1.3,1.28),ci(22.500,4.600,2.500)],
Q=[ST0(4.300,6.300)]+SOC+[COL,H('M10.200 7.300L16.700 11.900L22.500 7L28.300 11.900L34.800 7.300L29.300 18.900H15.700Z',18.9,1.22,1.22),ci(22.500,5.100,2.400)],
K=[ST0(4.300,6.300)]+SOC+[COL,H('M22.500 9.600C27 9.600 31.300 11 33 12.300L29 19.600H16L12 12.300C13.700 11 18 9.600 22.500 9.600Z',19.6,1.24,1.18),H('M20.900 1.900H24.100V4.100H26.600V7.100H24.100V9.900H20.900V7.100H18.400V4.100H20.900Z',19.6,1.15,1.16)])
EX={'B':H('M26.300 11.300L22.900 16.300',19.5,1.3,1.28)}
k=.139;kx=.151;ox,oy=22.7-131*kx,.900
N1=sx(BODY,kx,k,ox,oy);N2=sx(MANE,kx,k,ox+.35,oy);S45['N']=[N2,N1]+SOC
EXN=(sx(EYE,kx*1.12,k*1.250,ox-1.600,oy-2.600),sx(NAS,kx*1.200,k*1.200,ox-1.300,oy-3.400))
def syms():
    o=''
    for c in'wb':
        F,O,L=(f'var(--{c}f)',f'var(--{c}o)','var(--wo)' if c=='w' else 'var(--bl)')
        for p,ds in S45.items():
            ln=O if c=='w' else L
            b=''.join(f'<path d="{d}"/>' for d in ds)
            x=''
            if p in EX:x=f'<path d="{EX[p]}" fill="none"/>'
            if p=='N':x=f'<path d="{EXN[0]}{EXN[1]}" fill="{ln}" stroke="none"/>'
            halo=''if c=='w' else f'<g stroke="{O}" stroke-width="2.900">{b}</g>'
            o+=f'<symbol id="a{c}{p}" viewBox="0 0 45 45"><g fill="{F}" stroke-linejoin="round" stroke-linecap="round">{halo}<g stroke="{ln}" stroke-width="{1.450 if c=="w" else 1.150}">{b}{x}</g></g></symbol>'
    return o
# ---- grandes pieces au trait (120 x 240)
def tall(top,neck=None):
    y=top
    return [f'M50 {y}H70L73.500 156H46.500Z','M44 172H76C79 190 99 198 101 222H19C21 198 41 190 44 172Z',rr(14,221,92,13),rr(36,160,48,13),rr(41,150,38,10),rr(34,y-10,52,10)]
T=dict(
P=tall(134)+[ci(60,102,23)],
R=tall(110)+['M32 62H46V74H54V62H66V74H74V62H88V88L82 100H38L32 88Z'],
B=tall(106)+['M60 40C77 51 89 66 85 82L78 96H42L35 82C31 66 43 51 60 40Z',ci(60,32,8),'M74 53L61 74'],
Q=tall(92)+['M22 38L42 53L60 35L78 53L98 38L82 82H38Z',ci(60,27,8)],
K=tall(88)+['M60 32C76 32 92 37 99 42L83 78H37L21 42C28 37 44 32 60 32Z','M54.500 2H65.500V10H74V21H65.500V32H54.500V21H46V10H54.500Z'])
def shade(t):
    return ''
def tsyms():
    o=''
    for p,ds in T.items():
        op=[d for d in ds if d!='M74 53L61 74'];b=''.join(f'<path d="{d}"/>' for d in op);x='<path d="M74 53L61 74" fill="none"/>' if p=='B' else ''
        o+=f'<symbol id="l{p}" viewBox="0 0 120 240"><g fill="var(--lf,none)" stroke="var(--ls,#fff)" stroke-width="3" stroke-linejoin="round" stroke-linecap="round">{b}{x}</g></symbol>'
    return o
