"""Fotos do site institucional, recortadas na proporção exibida (2x), em webp."""
import os
from PIL import Image
C=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
R=os.path.join(C,'_ref'); IG=os.path.join(R,'ig'); OLD=os.path.join(R,'site-antigo'); EQ=os.path.join(R,'equipe')
OUT=os.path.join(C,'site-escritorio','img')
L=os.path.join(EQ,'lucas-porcaro','ig'); V=os.path.join(EQ,'vanessa-dalapaula','ig'); RA=os.path.join(EQ,'raissa-montesano','ig')
def crop(src,nome,ratio,cx=.5,cy=.5,w=None,box=None,q=86):
    im=Image.open(src).convert('RGB')
    if box:
        W,H=im.size; im=im.crop(tuple(int(v*(W if i%2==0 else H)) for i,v in enumerate(box)))
    W,H=im.size
    if W/H>ratio: nw,nh=int(H*ratio),H
    else: nw,nh=W,int(W/ratio)
    x=int(min(max(cx*W-nw/2,0),W-nw)); y=int(min(max(cy*H-nh/2,0),H-nh))
    im=im.crop((x,y,x+nw,y+nh))
    if w and im.width>w: im=im.resize((w,int(w/ratio)),Image.LANCZOS)
    im.save(os.path.join(OUT,nome+'.webp'),quality=q,method=6); print(nome,im.size)
# hero: a banca de defesa, os dois sócios de toga (post 091 do Lucas, mesmo júri do 266 do Marcos)
crop(os.path.join(L,'091_CkHVx9mrgDJ_4.jpg'),'hero',4/5,box=(.33,0,1,1),cy=.5,w=1000)
crop(os.path.join(L,'091_CkHVx9mrgDJ_4.jpg'),'og',1200/630,box=(.33,0,1,1),cy=.32,w=1200,q=82)
# equipe 4:5
crop(os.path.join(OLD,'DSC_0634-copiar.jpg'),'equipe/marcos',4/5,cx=.63,w=800)
crop(os.path.join(OLD,'DSC_0714.jpg'),'equipe/lucas',4/5,cx=.47,w=800)
crop(os.path.join(V,'018_DdIT07QjANS_1.jpg'),'equipe/vanessa',4/5,cy=.0,w=800)
crop(os.path.join(RA,'014_C7FjkHUr2S-.jpg'),'equipe/raissa',4/5,cx=.55,w=800)
crop(os.path.join(IG,'147_C9A2C9ABnvw.jpg'),'escritorio',4/5,cx=.55,w=900)
G=[(os.path.join(L,'001_DOuSEF-kY2U.jpg'),.42,.5),
   (os.path.join(IG,'209_CzD9bokrHMe_1.jpg'),.55,.5),
   (os.path.join(RA,'010_DQfsK2XiXNE.jpg'),.5,.5),
   (os.path.join(L,'023_DSdwzYGkZ-N_1.jpg'),.5,.4),
   (os.path.join(IG,'043_DUdZMmQDvud.jpg'),.5,.35),
   (os.path.join(V,'110_DMNbDXRMbzv_3.jpg'),.5,.45),
   (os.path.join(L,'006_Db5zVOFHHm4_15.jpg'),.6,.4),
   (os.path.join(IG,'033_DWFMcBxDd8p_1.jpg'),.5,.5)]
for i,(f,cx,cy) in enumerate(G,1): crop(f,f'tribuna/t{i}',4/5,cx,cy,w=720)
# hero e og espelhados: o Lucas fica do lado de "Porcaro" e o Marcos do lado de "Paladini"
from PIL import ImageOps
for f in ('hero','og'):
    fp=os.path.join(OUT,f+'.webp'); ImageOps.mirror(Image.open(fp)).save(fp,quality=86,method=6)

# ===== multipágina: galerias por advogado (4:5, 720x900) e fotos do escritório =====
GAL={
 'marcos-paladini':[(os.path.join(IG,'209_CzD9bokrHMe_1.jpg'),.55,.5),(os.path.join(IG,'033_DWFMcBxDd8p_1.jpg'),.5,.5),(os.path.join(IG,'266_CkqNcBcrce9.jpg'),.5,.5),(os.path.join(IG,'043_DUdZMmQDvud.jpg'),.5,.35),(os.path.join(IG,'284_ChuWWoyrV9H.jpg'),.42,.55),(os.path.join(IG,'316_B9g-u_SB1aG_2.jpg'),.5,.5)],
 'lucas-porcaro':[(os.path.join(L,'001_DOuSEF-kY2U.jpg'),.42,.5),(os.path.join(L,'023_DSdwzYGkZ-N_1.jpg'),.5,.4),(os.path.join(L,'006_Db5zVOFHHm4_15.jpg'),.6,.4),(os.path.join(L,'069_CvqnOEjLF3Y_4.jpg'),.45,.5),(os.path.join(L,'033_DJDMCVIxz25_5.jpg'),.5,.5),(os.path.join(L,'049_C7NaDi7uWDM_v.jpg'),.5,.45)],
 'raissa-montesano':[(os.path.join(RA,'010_DQfsK2XiXNE.jpg'),.5,.5),(os.path.join(RA,'013_C7K1s6KLJZZ.jpg'),.5,.5),(os.path.join(RA,'012_C-IibyMuA6e.jpg'),.55,.5),(os.path.join(RA,'018_CrgnD7GumqT_1.jpg'),.5,.5)],
 'vanessa-dalapaula':[(os.path.join(V,'110_DMNbDXRMbzv_3.jpg'),.5,.45),(os.path.join(V,'110_DMNbDXRMbzv_1.jpg'),.5,.5),(os.path.join(V,'110_DMNbDXRMbzv_2.jpg'),.5,.5),(os.path.join(V,'039_DZ29caEsKrA.jpg'),.5,.5),(os.path.join(V,'006_DfDkVKcghn2.jpg'),.5,.5),(os.path.join(V,'080_DUKFgB0jLrD_1.jpg'),.5,.5)],
}
for slug,fs in GAL.items():
    os.makedirs(os.path.join(OUT,'equipe',slug),exist_ok=True)
    for i,(f,cx,cy) in enumerate(fs,1): crop(f,f'equipe/{slug}/g{i}',4/5,cx,cy,w=720)
crop(os.path.join(V,'006_DfDkVKcghn2.jpg'),'escritorio-2',4/5,cx=.5,w=900)
crop(os.path.join(V,'080_DUKFgB0jLrD_1.jpg'),'escritorio-3',4/5,cx=.5,w=900)
