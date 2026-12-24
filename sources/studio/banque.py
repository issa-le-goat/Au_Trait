"""Decoupe les enregistrements libres et les range dans maquette/sons.json (mp3 en base64)."""
import subprocess,json,base64,os,sys,numpy as np
D=sys.argv[1]; K=D+'/game-sound-effects/package/public/sounds/'; C=D+'/chess-console/package/assets/sounds/chess_console_sounds.mp3'
def load(f,a=None,d=None):
    c=['ffmpeg','-v','error']+(['-ss',str(a),'-t',str(d)] if a is not None else [])+['-i',f,'-ac','1','-ar','44100','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).copy()
def net(m,mx,rev=0):
    pk=abs(m).max();i=max(0,np.argmax(abs(m)>pk*.06)-90);m=m[i:i+int(mx*44100)].copy()
    e=np.sqrt(np.convolve(m**2,np.ones(441)/441,'same'));z=np.where(e>e.max()*.004)[0][-1];m=m[:min(len(m),z+600)]
    f=min(len(m)//3,1300);m[-f:]*=np.linspace(1,0,f)**1.5;m[:40]*=np.linspace(0,1,40)
    if rev:m=m[::-1].copy()
    # meme force percue : on aligne l'energie des 60 ms les plus fortes, sans depasser la crete
    w=np.sqrt(np.convolve(m**2,np.ones(2646)/2646,'same').max());return m*min(.2/w,.95/abs(m).max())
I=K+'impact-sounds/impact';R=K+'rpg-audio/';J=K+'casino-audio/'
B={'coup':[(C,a,.4) for a in (4.5,4.95,5.4,5.85)],'prise':[(C,a,.42) for a in (6.3,6.75,7.2)],'roque':[(C,7.65,.36)],
 'bois':[(I+f'Wood_medium_00{i}.mp3',0,.33) for i in (0,2,3)],'boisl':[(I+f'Wood_heavy_00{i}.mp3',0,.31) for i in (0,3)],'planche':[(I+f'Plank_medium_00{i}.mp3',0,.5) for i in (0,4)],
 'grave':[(I+'Punch_heavy_000.mp3',0,.6),(I+'Punch_heavy_003.mp3',0,.5)],'sourd':[(I+'Soft_heavy_001.mp3',0,.5)],'metal':[(I+f'Metal_heavy_00{i}.mp3',0,.3) for i in (1,3)],'plaque':[(I+'Plate_heavy_004.mp3',0,.55)],
 'livre':[(R+'bookClose.mp3',0,.2),(R+'bookPlace1.mp3',0,.26),(R+'bookPlace3.mp3',0,.25)],'loquet':[(R+'metalLatch.mp3',0,.22)],'verrou':[(R+'metalClick.mp3',0,.4)],'porte':[(R+'doorOpen_2.mp3',0,.9)],'grince':[(R+'creak1.mp3',0,.5)],
 'jeton':[(J+f'chip-lay-{i}.mp3',0,.15) for i in (1,2)]+[(J+'chips-stack-1.mp3',0,.2)],'pile':[(J+'chips-stack-3.mp3',0,.35),(J+'chips-stack-6.mp3',0,.2)],'pluie':[(J+'chips-handle-1.mp3',0,.6),(J+'chips-handle-4.mp3',0,.32),(J+'chips-handle-6.mp3',0,.42)],
 'des':[(J+'dice-throw-2.mp3',0,.3),(J+'dice-throw-1.mp3',0,.35)],'clic':[(K+'interface-sounds/click_001.mp3',0,.1)]}
out={}
def enc(m):
    r=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','44100','-ac','1','-i','-','-c:a','libmp3lame','-b:a','96k','-f','mp3','-map_metadata','-1','-'],input=m.astype(np.float32).tobytes(),capture_output=True,check=True).stdout
    return base64.b64encode(r).decode()
for k,L in B.items():out[k]=[enc(net(load(*x),x[2])) for x in L]
out['aspire']=[enc(net(load(I+'Plate_heavy_004.mp3',0,.56),.56,1))]
json.dump(out,open('studio/sons.json','w'),separators=(',',':'));print(sum(map(len,out.values())),'sons,',os.path.getsize('studio/sons.json')//1024,'Ko')
