from pathlib import Path
import json
import pandas as pd
import geopandas as gpd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import svgwrite
import plotly.graph_objects as go
from plotly.subplots import make_subplots

ROOT = Path(__file__).resolve().parents[1]
FIG = ROOT/'figures'; INT = FIG/'interactive'; RES = ROOT/'results'; DATA = ROOT/'data'/'public'
FIG.mkdir(exist_ok=True); INT.mkdir(exist_ok=True)


def box(ax,x,y,w,h,fc,ec='#CBD5E1',lw=1.3,r=0.018):
    p=FancyBboxPatch((x,y),w,h,boxstyle=f'round,pad=0.008,rounding_size={r}',facecolor=fc,edgecolor=ec,linewidth=lw)
    ax.add_patch(p); return p

def arrow(ax,a,b,color='#64748B',lw=1.5,rad=0.0):
    p=FancyArrowPatch(a,b,arrowstyle='-|>',mutation_scale=13,linewidth=lw,color=color,connectionstyle=f'arc3,rad={rad}')
    ax.add_patch(p); return p

def build_architecture():
    """Readable vertical chronology with explicit leakage-safe external screening."""
    fig, ax = plt.subplots(figsize=(10.5, 12.0))
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis('off')

    ax.text(0.05, 0.982, 'Verification-gated geospatial AI pipeline',
            fontsize=24, fontweight='bold', va='top', color='#0F172A')
    ax.text(0.05, 0.948,
            'Development/model freeze → external screening → exact target-city verification',
            fontsize=11.2, va='top', color='#475569')

    rows = [
        (0.74, '#EFF6FF', '#2563EB', '01', 'EARTH OBSERVATION & GIS'),
        (0.52, '#F5F3FF', '#7C3AED', '02', 'DEVELOPMENT & MODEL FREEZE'),
        (0.30, '#ECFDF5', '#059669', '03', 'EXTERNAL CANDIDATE SCREENING'),
        (0.08, '#FFF7ED', '#EA580C', '04', 'EXACT EXTERNAL VERIFICATION'),
    ]

    for y, fc, accent, num, title in rows:
        box(ax, 0.05, y, 0.90, 0.18, fc, r=0.016)
        ax.text(0.085, y+0.145, num, fontsize=14, fontweight='bold', color=accent, va='center')
        ax.text(0.135, y+0.145, title, fontsize=15.3, fontweight='bold', color=accent, va='center')

    def stage_boxes(y, labels, fills, edgecolors=None, widths=(0.25,0.25,0.25), notes=None):
        xs=[0.095,0.385,0.675]
        if edgecolors is None: edgecolors=['#CBD5E1']*3
        for i,(x,w,l,fc,ec) in enumerate(zip(xs,widths,labels,fills,edgecolors)):
            box(ax,x,y+0.038,w,0.085,fc,ec,r=0.012)
            lines=l.split('\n')
            if len(lines)==1:
                ax.text(x+w/2,y+0.081,lines[0],ha='center',va='center',fontsize=11.0,fontweight='bold')
            else:
                ax.text(x+w/2,y+0.088,'\n'.join(lines),ha='center',va='center',fontsize=10.2,fontweight='bold',linespacing=1.18)
            if notes and notes[i]:
                ax.text(x+w/2,y+0.047,notes[i],ha='center',va='center',fontsize=8.2,color='#475569')
        arrow(ax,(xs[0]+widths[0],y+0.081),(xs[1],y+0.081),lw=1.5)
        arrow(ax,(xs[1]+widths[1],y+0.081),(xs[2],y+0.081),lw=1.5)

    # Stage 1
    stage_boxes(
        0.74,
        ['WorldCover 2020\nDynamic World 2020\nCopernicus LCFM 2020\nFABDEM + OSM',
         'Spatial harmonization\n& quality assurance',
         'Analysis-ready\ngeospatial features'],
        ['white','#DBEAFE','#BFDBFE'],
        notes=[None,'CRS · NoData · class mapping','metric path geometry']
    )

    # Stage 2
    stage_boxes(
        0.52,
        ['Khulna development\nexact P.1812-7 targets',
         'Direct ML +\nFSPL-residual ML',
         'FROZEN model\nspecification'],
        ['white','#EDE9FE','#DDD6FE'],
        edgecolors=['#CBD5E1','#C4B5FD','#A78BFA'],
        notes=['training targets + features','spatial CV + held-out audit','features · models · hyperparameters']
    )

    # Stage 3
    stage_boxes(
        0.30,
        ['Sylhet / Chattogram\nEO + terrain + geometry',
         'Frozen surrogates\npredict target-city loss',
         'Frozen candidate pools\nK = 512 · 256 · 128'],
        ['white','#D1FAE5','#A7F3D0'],
        edgecolors=['#CBD5E1','#6EE7B7','#34D399'],
        notes=[None,None,'NO exact target labels used for ranking']
    )

    # Stage 4
    stage_boxes(
        0.08,
        ['After pool freeze\nopen exact target P.1812',
         'Exact robust MILP\ninside each frozen pool',
         'Verified planning result\nobjective + site recovery'],
        ['white','#FFEDD5','#FED7AA'],
        edgecolors=['#CBD5E1','#FDBA74','#EA580C'],
        notes=['target-city matrices','fixed site budget','compare with full-candidate reference']
    )

    # Inter-stage arrows, centered and unobtrusive.
    for y1,y2 in [(0.74,0.70),(0.52,0.48),(0.30,0.26)]:
        arrow(ax,(0.50,y1),(0.50,y2),lw=2.0,color='#334155')

    ax.text(0.5, 0.025,
            'Key chronology: external candidate ranking is frozen before exact target-city verification is opened.',
            ha='center', va='center', fontsize=10.5, fontweight='bold', color='#334155')

    fig.savefig(FIG/'01_research_architecture.svg', bbox_inches='tight')
    fig.savefig(FIG/'01_research_architecture.png', dpi=220, bbox_inches='tight')
    plt.close(fig)

def build_geography():
    data=gpd.read_file(DATA/'natural_earth_south_asia.geojson'); nc='name' if 'name' in data.columns else data.columns[0]; bd=data[data[nc].eq('Bangladesh')].copy()
    cities=pd.DataFrame([{'city':'Khulna','role':'Development','lon':89.5403,'lat':22.8456},{'city':'Sylhet','role':'Primary external validation','lon':91.8687,'lat':24.8949},{'city':'Chattogram','role':'Implementation-corrected replication','lon':91.7832,'lat':22.3569}]); pts=gpd.GeoDataFrame(cities,geometry=gpd.points_from_xy(cities.lon,cities.lat),crs='EPSG:4326')
    context_m=data.to_crs('EPSG:3857'); bd_m=bd.to_crs('EPSG:3857'); pts_m=pts.to_crs('EPSG:3857'); fig=plt.figure(figsize=(9.4,8)); ax=fig.add_axes([.08,.08,.68,.84]); ax_in=fig.add_axes([.71,.66,.25,.25]); bd_m.plot(ax=ax,facecolor='#EEF5F9',edgecolor='#334155',linewidth=1.4)
    minx,miny,maxx,maxy=bd_m.total_bounds; ax.set_xlim(minx-(maxx-minx)*.10,maxx+(maxx-minx)*.10); ax.set_ylim(miny-(maxy-miny)*.08,maxy+(maxy-miny)*.08); ax.set_axis_off(); mm={'Development':'o','Primary external validation':'s','Implementation-corrected replication':'D'}
    for _,r in pts_m.iterrows(): ax.scatter(r.geometry.x,r.geometry.y,marker=mm[r.role],s=120,edgecolor='white',linewidth=1.2,zorder=5)
    offs={'Khulna':(18,-12),'Sylhet':(18,8),'Chattogram':(18,-18)}
    for _,r in pts_m.iterrows():
        dx,dy=offs[r.city]; ax.annotate(f'{r.city}\n{r.role}',xy=(r.geometry.x,r.geometry.y),xytext=(dx,dy),textcoords='offset points',fontsize=10.5,fontweight='bold' if r.city=='Khulna' else 'normal',va='center',bbox=dict(boxstyle='round,pad=0.35',fc='white',ec='#CBD5E1',alpha=.96),arrowprops=dict(arrowstyle='-',linewidth=.8),zorder=6)
    kh=pts_m[pts_m.city.eq('Khulna')].iloc[0]
    for target,rad in [('Sylhet',.10),('Chattogram',-.10)]: tr=pts_m[pts_m.city.eq(target)].iloc[0]; ax.add_patch(FancyArrowPatch((kh.geometry.x,kh.geometry.y),(tr.geometry.x,tr.geometry.y),arrowstyle='-|>',mutation_scale=13,linewidth=1.5,linestyle='--',connectionstyle=f'arc3,rad={rad}',alpha=.75,zorder=3))
    ax.set_title('Geographic transfer design across Bangladesh',loc='left',fontsize=17,fontweight='bold',pad=12); ax.text(0,1.005,'Frozen model specification transferred from Khulna to two external domains',transform=ax.transAxes,fontsize=10.5,color='#475569',va='bottom'); context_m.plot(ax=ax_in,facecolor='#F8FAFC',edgecolor='#94A3B8',linewidth=.6); bd_m.plot(ax=ax_in,facecolor='#BFDBFE',edgecolor='#1D4ED8',linewidth=1); ax_in.set_axis_off(); ax_in.set_title('South Asia context',fontsize=9.5,pad=2); fig.text(.08,.025,'City-level locator only — no candidate-site coordinates or unpublished deployment locations are shown. Made with Natural Earth.',fontsize=9.2,color='#64748B'); fig.savefig(FIG/'02_study_geography.svg',bbox_inches='tight'); fig.savefig(FIG/'02_study_geography.png',dpi=220,bbox_inches='tight'); plt.close(fig)
    gj=json.loads(bd.to_json()); p=go.Figure(); p.add_trace(go.Choropleth(geojson=gj,locations=[0],z=[1],colorscale=[[0,'#DBEAFE'],[1,'#DBEAFE']],showscale=False,marker_line_color='#334155',marker_line_width=1.2,hoverinfo='skip')); symbols={'Development':'circle','Primary external validation':'square','Implementation-corrected replication':'diamond'}
    for _,r in cities.iterrows(): p.add_trace(go.Scattergeo(lon=[r.lon],lat=[r.lat],text=[f'{r.city}<br>{r.role}'],mode='markers+text',marker=dict(size=12,symbol=symbols[r.role],line=dict(width=1)),textposition='top center',name=r.city,hovertemplate='%{text}<extra></extra>'))
    p.update_geos(projection_type='mercator',fitbounds='locations',showcountries=True,countrycolor='#CBD5E1',showland=True,landcolor='white',showocean=False); p.update_layout(title='Study geography and external transfer design',height=700,margin=dict(l=20,r=20,t=60,b=20),template='plotly_white'); p.write_html(INT/'02_study_geography_interactive.html',include_plotlyjs='cdn')

def txt(dwg,text,x,y,size=16,weight='normal',anchor='start',fill='#0F172A'):
    return dwg.text(text,insert=(x,y),font_size=size,font_family='Arial, sans-serif',font_weight=weight,text_anchor=anchor,fill=fill)
def rounded(dwg,x,y,w,h,fill,stroke='#E2E8F0',rx=12,sw=1):
    return dwg.rect(insert=(x,y),size=(w,h),rx=rx,ry=rx,fill=fill,stroke=stroke,stroke_width=sw)

def build_dashboard():
    d=pd.read_csv(RES/'external_validation_summary.csv').rename(columns={'external_domain':'domain','verified_pool_size':'verified_pool','candidate_reduction_pct':'reduction_pct','study_role':'role'}); d['exact_links']=d.domain.map({'Sylhet':13667145,'Chattogram':5560452}); W,H=1320,680; dwg=svgwrite.Drawing(str(FIG/'03_external_validation_dashboard.svg'),size=(W,H),profile='full'); dwg.add(dwg.rect(insert=(0,0),size=(W,H),fill='white')); dwg.add(txt(dwg,'External validation: substantial search reduction with exact deployment recovery',70,58,27,'700')); dwg.add(txt(dwg,'Frozen external transfer • exact P.1812 model verification • exact robust MILP',70,88,14,fill='#475569'))
    for i,(v,l) in enumerate([('3','land-cover scenarios'),('19.23M','external exact links'),('2','external domains'),('8','sites in final budget')]): x=70+i*300; dwg.add(rounded(dwg,x,118,265,95,'#F8FAFC')); dwg.add(txt(dwg,v,x+20,158,28,'700')); dwg.add(txt(dwg,l,x+20,187,13,fill='#64748B'))
    for idx,r in d.iterrows():
        x,y=70+idx*620,245; dwg.add(rounded(dwg,x,y,560,330,'#FFFFFF','#CBD5E1',16,1.4)); dwg.add(txt(dwg,r.domain,x+28,y+45,24,'700')); dwg.add(txt(dwg,r.role,x+28,y+70,13,fill='#64748B')); full=int(r.full_candidates); pool=int(r.verified_pool); red=float(r.reduction_pct); dwg.add(txt(dwg,f'{full:,}',x+28,y+130,32,'700')); dwg.add(txt(dwg,'full candidates',x+28,y+154,12,fill='#64748B')); dwg.add(txt(dwg,'→',x+210,y+139,30,'700',fill='#94A3B8')); dwg.add(txt(dwg,f'{pool:,}',x+280,y+130,32,'700')); dwg.add(txt(dwg,'verified pool',x+280,y+154,12,fill='#64748B')); dwg.add(rounded(dwg,x+392,y+99,135,62,'#ECFDF5','#A7F3D0',12,1)); dwg.add(txt(dwg,f'{red:.1f}%',x+459.5,y+128,23,'700','middle','#047857')); dwg.add(txt(dwg,'reduction',x+459.5,y+149,11,anchor='middle',fill='#047857')); bx,by,bw=x+28,y+195,500; dwg.add(dwg.rect(insert=(bx,by),size=(bw,18),rx=9,fill='#E2E8F0')); dwg.add(dwg.rect(insert=(bx,by),size=(bw*pool/full,18),rx=9,fill='#2563EB')); links=int(r.exact_links); dwg.add(txt(dwg,f'{links/1e6:.2f}M',x+28,y+285,23,'700')); dwg.add(txt(dwg,'exact P.1812 link evaluations',x+28,y+310,12,fill='#64748B')); dwg.add(rounded(dwg,x+310,y+262,218,58,'#FFF7ED','#FED7AA',10,1)); dwg.add(txt(dwg,'Exact reference deployment',x+419,y+287,12.5,'700','middle','#C2410C')); dwg.add(txt(dwg,'recovered',x+419,y+307,12,anchor='middle',fill='#C2410C'))
    dwg.add(txt(dwg,'Surrogate screening reduces search; the standards-based P.1812 reference and exact optimization verify the decision.',W/2,638,15,'600','middle','#334155')); dwg.save()
    p=make_subplots(rows=1,cols=2,specs=[[{'type':'funnel'},{'type':'bar'}]],subplot_titles=('Candidate screening','Exact P.1812 evaluation scale'))
    for _,r in d.iterrows(): p.add_trace(go.Funnel(name=r.domain,y=['Full candidates','Verified pool'],x=[r.full_candidates,r.verified_pool],textinfo='value+percent initial'),row=1,col=1)
    p.add_trace(go.Bar(x=d.domain,y=d.exact_links/1e6,text=[f'{v/1e6:.2f}M' for v in d.exact_links],textposition='outside',name='Exact P.1812 evaluations'),row=1,col=2); p.update_layout(title='External validation dashboard',template='plotly_white',height=620); p.write_html(INT/'03_external_validation_dashboard.html',include_plotlyjs='cdn')

def build_prediction():
    d=pd.read_csv(RES/'prediction_planning_summary.csv').rename(columns={'mean_external_MAE_dB':'mae','exact_robust_objective_at_K128':'z'}); W,H=1320,735; dwg=svgwrite.Drawing(str(FIG/'04_prediction_vs_planning.svg'),size=(W,H),profile='full'); dwg.add(dwg.rect(insert=(0,0),size=(W,H),fill='white')); dwg.add(txt(dwg,'Prediction accuracy and decision quality can rank models differently',70,58,27,'700')); dwg.add(txt(dwg,'K = 128 external screening • lower MAE is better • higher verified robust objective is better',70,88,14,fill='#475569'))
    for idx,dom in enumerate(['Sylhet','Chattogram']):
        x,y=70+idx*620,125; dwg.add(rounded(dwg,x,y,560,485,'#FFFFFF','#CBD5E1',16,1.4)); dwg.add(txt(dwg,dom,x+28,y+44,23,'700')); s=d[d.domain.eq(dom)].set_index('model'); dmae=float(s.loc['Direct','mae']); rmae=float(s.loc['FSPL-residual','mae']); dz=float(s.loc['Direct','z']); rz=float(s.loc['FSPL-residual','z']); dwg.add(txt(dwg,'A  Link prediction',x+28,y+88,14,'700',fill='#334155')); dwg.add(txt(dwg,'Mean external MAE (dB)',x+28,y+111,11,fill='#64748B')); base=y+155; maxm=6.2; pw=390
        for lab,val,off,col in [('Direct',dmae,0,'#2563EB'),('Residual',rmae,45,'#059669')]: yy=base+off; dwg.add(txt(dwg,lab,x+28,yy,12,'600')); dwg.add(dwg.rect(insert=(x+120,yy-14),size=(pw*val/maxm,16),rx=8,fill=col)); dwg.add(txt(dwg,f'{val:.3f}',x+120+pw*val/maxm+10,yy,12,'600'))
        dwg.add(rounded(dwg,x+28,base+72,255,42,'#ECFDF5','#A7F3D0',10,1)); dwg.add(txt(dwg,'Lower MAE → FSPL-residual',x+155,base+98,12,'700','middle','#047857')); dy=y+310; dwg.add(txt(dwg,'B  Exact downstream planning',x+28,dy,14,'700',fill='#334155')); dwg.add(txt(dwg,'Normalized robust objective z',x+28,dy+23,11,fill='#64748B')); zmin,zmax,ax0,aw=.92,.965,x+120,390; ay=dy+52; dwg.add(dwg.line(start=(ax0,ay),end=(ax0+aw,ay),stroke='#CBD5E1',stroke_width=1))
        for tick in [.92,.94,.96]: tx=ax0+aw*(tick-zmin)/(zmax-zmin); dwg.add(dwg.line(start=(tx,ay-4),end=(tx,ay+4),stroke='#94A3B8',stroke_width=1)); dwg.add(txt(dwg,f'{tick:.2f}',tx,ay-9,9,anchor='middle',fill='#64748B'))
        zx=lambda z: ax0+aw*(z-zmin)/(zmax-zmin)
        for lab,val,yy,col in [('Direct',dz,dy+88,'#2563EB'),('Residual',rz,dy+133,'#059669')]: dwg.add(txt(dwg,lab,x+28,yy,12,'600')); dwg.add(dwg.line(start=(ax0,yy-6),end=(zx(val),yy-6),stroke=col,stroke_width=14,stroke_linecap='round')); dwg.add(dwg.circle(center=(zx(val),yy-6),r=7,fill=col)); dwg.add(txt(dwg,f'{val:.6f}',x+410,yy,12,'600'))
        dwg.add(rounded(dwg,x+28,y+425,245,42,'#EFF6FF','#BFDBFE',10,1)); dwg.add(txt(dwg,'Higher z → Direct',x+150,y+451,12,'700','middle','#1D4ED8'))
    dwg.add(rounded(dwg,245,645,830,56,'#F8FAFC','#CBD5E1',12,1.2)); dwg.add(txt(dwg,'Decision-oriented result: lower prediction error does not guarantee the better verified planning decision.',660,679,15,'700','middle','#334155')); dwg.save()
    p=make_subplots(rows=1,cols=2,subplot_titles=('Mean external MAE (lower is better)','Exact robust objective at K=128 (higher is better)'))
    for m,c in [('Direct','#2563EB'),('FSPL-residual','#059669')]: s=d[d.model.eq(m)]; p.add_trace(go.Bar(x=s.domain,y=s.mae,name=m,marker_color=c),row=1,col=1); p.add_trace(go.Bar(x=s.domain,y=s.z,name=m,marker_color=c,showlegend=False),row=1,col=2)
    p.update_layout(title='Prediction vs planning ranking inversion',template='plotly_white',barmode='group',height=600); p.write_html(INT/'04_prediction_vs_planning.html',include_plotlyjs='cdn')

def main():
    build_architecture(); build_geography(); build_dashboard(); build_prediction(); print('Built professor-facing public figures.')

if __name__=='__main__': main()
