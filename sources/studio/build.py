import os,shutil
def chess():
    """chess.js, meme resultat mais plus vite : la notation d'un coup ne regarde que les pieces qui peuvent aller sur la case, et lire un coup n'essaie que ceux qui lui ressemblent.
    Compare a l'original par outils/chess-vite.js"""
    c=open('node_modules/chess.js/chess.js').read()
    def r(a,b):
        nonlocal c
        assert c.count(a)==1,(a,c.count(a));c=c.replace(a,b)
    r("""    var moves = generate_moves({ legal: !sloppy })

    var from = move.from
    var to = move.to
    var piece = move.piece
""","""    var from = move.from
    var to = move.to
    var piece = move.piece
    if (piece === PAWN || piece === KING) return ''
    var moves = []
    for (var q = SQUARES.a8; q <= SQUARES.h1; q++) {
      if (q & 0x88) {
        q += 7
        continue
      }
      if (q === from || board[q] == null || board[q].type !== piece || board[q].color !== turn) continue
      if (ATTACKS[q - to + 119] & (1 << SHIFTS[piece])) moves = moves.concat(generate_moves({ legal: !sloppy, square: algebraic(q) }))
    }
""")
    r("""    var moves = generate_moves()
    for (var i = 0, len = moves.length; i < len; i++) {
      // try the strict""","""    var moves = generate_moves()
    var lu = !sloppy && /^([NBRQK])?[a-h]?[1-8]?x?([a-h][1-8])[NBRQnbrq]?$/.exec(clean_move)
    if (lu) {
      var but = SQUARES[lu[2]]
      var quoi = lu[1] ? lu[1].toLowerCase() : PAWN
      moves = moves.filter(function (m) {
        return m.to === but && m.piece === quoi
      })
    }
    for (var i = 0, len = moves.length; i < len; i++) {
      // try the strict""")
    return c
h=open('studio/app.html').read();d=open('data.js').read().split("if(typeof module")[0]+open('data2.js').read()+open('lessons.js').read().split('if(typeof module')[0]+'const DEMO='+open('demo.json').read()+';'
os.makedirs('studio/maquette',exist_ok=True)
for f in (os.listdir('out') if os.path.isdir('out') else []):
    if f not in('index.html','w.html'):shutil.copy('out/'+f,'studio/maquette/'+f)
h=h.replace('@@PIECES@@',open('studio/pieces.txt').read()).replace('@@CHESS@@',chess()).replace('@@DATA@@',d)
open('studio/maquette/index.html','w').write(h)
