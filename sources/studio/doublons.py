"""Deux fonctions du meme nom : la derniere efface l'autre sans prevenir. La construction s'arrete."""
import collections,re
s=open('studio/app.html').read();s=s[s.rindex('\n{\nconst $='):]
d=[k for k,v in collections.Counter(re.findall(r'^(?:async )?function (\w+)\(',s,re.M)).items() if v>1 and k not in('load','att')]  # ces deux-la vivent chacune dans leur bloc
assert not d,('fonctions en double',d)
