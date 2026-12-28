# From rendered layers to every picture the catalogue and the website use.
# Usage: python3 stills.py <layers folder>       (only the worlds found there are updated)
import sys,os,json,glob; from multiprocessing import Pool; from PIL import Image; from pack import compose
HERE=os.path.dirname(os.path.abspath(__file__)); L=os.path.abspath(sys.argv[1])+'/'; C=HERE+'/../catalogue/'; I=os.path.abspath(HERE+'/../../united-flowers/assets/img')+'/'; os.makedirs(C+'bg',exist_ok=True)
BRAND='unigold-sheet buttercup bakers hanan-ghee linda saba-ghee hanan-oil lamia zlight khlood nakhil uf-sunflower ghoson'.split(); OPEN='cover sprout fats oils own'.split(); PLANT='i-sunflower i-corn i-canola i-soy i-palm i-olive'.split()
ITEM='unigold-pastry shortening hanan-butter saba-margarine saba-fenugreek hanan-canola hanan-corn lamia-sfo lamia-corn i-corn-lamia i-corn-z uf-soy i-oil'.split(); WIDE='w-lamia w-olive w-ufvo w-khlood'.split(); DISH=['d-'+n for n in 'popcorn donuts cookies pancakes kunafa salad eggs falafel'.split()]
jpg=lambda i,n,q=88:i.convert('RGB').save(C+n+'.jpg',quality=q,optimize=True); web=lambda i,n,q=82:i.save(I+n+'.webp',quality=q,method=6)
def sq(i,n): y=round(i.height*(.23 if n.startswith('i-') else .185)); return i.crop((0,y,i.width,y+i.width))      # the same crop as data-cut in build.mjs
def do(n):
    if n in WIDE: web(compose(L,n,1600),n); return n
    i=compose(L,n,1240)
    if n in BRAND+OPEN+DISH: jpg(i,n); jpg(compose(L,n,1240,False),'bg/'+n,92)
    if n in ITEM+PLANT+['khlood-tin','uf-tin','zlight-sfo']: jpg(sq(i,n).resize((720,720),Image.LANCZOS),n)
    if n in BRAND+ITEM+['i-olive','i-palm']: web(sq(i,n).resize((1080,1080),Image.LANCZOS),'n-'+n)
    if n in BRAND+PLANT+DISH: web(i.resize((960,1358),Image.LANCZOS),'t-'+n,80)
    return n
if __name__=='__main__':
    N=[os.path.basename(f)[:-5] for f in sorted(glob.glob(L+'*.json'))]
    with Pool(int(os.environ.get('JOBS','2'))) as p: d=p.map(do,N,1)
    for f in glob.glob(L+'[bc]-*.png'): n=os.path.basename(f)[:-4]; jpg(Image.open(f),n); d.append(n)
    missing=[n for n in BRAND+OPEN+PLANT+ITEM+WIDE+DISH+['khlood-tin','uf-tin','zlight-sfo'] if n not in d]; print(len(d),'pictures updated;','not rendered yet: '+' '.join(missing) if missing else 'nothing missing')
