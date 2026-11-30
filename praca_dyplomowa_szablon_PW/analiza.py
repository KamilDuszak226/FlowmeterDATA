#!/usr/bin/env python3
"""Reproduce calculations and plots. No synthetic measurements are generated.

Run in this folder: python analiza.py
Required: Python >=3.10, numpy, matplotlib.
Input: dane/Flowmeter_Workspace.dwf3work (original supplied workspace).
The Qt archive decoding and the interpretation of its binary metadata are
documented here; they are not a replacement for export from WaveForms.
"""
from pathlib import Path
import csv
import hashlib
import json
import struct
import zlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

ROOT = Path(__file__).resolve().parent
FIG = ROOT / 'img'
DATA = ROOT / 'dane'
FIG.mkdir(exist_ok=True)
DATA.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 12,
                     'axes.spines.top': False, 'axes.spines.right': False,
                     'savefig.bbox': 'tight'})

def archive_entries(path):
    raw = path.read_bytes()
    pos = 0
    out = {}
    while pos < len(raw):
        name_len = struct.unpack_from('>I', raw, pos)[0]
        pos += 4
        name = raw[pos:pos+name_len].decode('utf-16-be').rstrip('\x00').lstrip('/')
        pos += name_len
        record_len, expanded_len = struct.unpack_from('>II', raw, pos)
        pos += 8
        payload = zlib.decompress(raw[pos:pos+record_len-4])
        pos += record_len - 4
        if len(payload) != expanded_len:
            raise ValueError('Unexpected uncompressed length: ' + name)
        if name in out:
            raise ValueError('Duplicate archive name: ' + name)
        out[name] = payload
    if pos != len(raw):
        raise ValueError('Incomplete archive')
    return out

diam = .010
area = np.pi * diam**2 / 4
b_fields = [.2720, .0415]
q_lpm = np.array([.1, .3, .5, 1., 2., 5.])
v = (q_lpm / 60000) / area
u = np.outer(v * diam, b_fields)
with (DATA/'model_napiecia.csv').open('w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['Q_L_min', 'v_m_s', 'U_272mT_uV', 'U_41_5mT_uV',
                'output_G100_272mT_mV', 'output_G100_41_5mT_mV'])
    for q, vel, (un, ue) in zip(q_lpm, v, u):
        w.writerow([q, vel, un*1e6, ue*1e6, un*1e5, ue*1e5])
vol_top = np.pi * .04**2 * .08
vol_cone = np.pi*.08/3*(.04**2 + .04*.005 + .005**2)
vol_neck = area * .04
geometry = {'D_channel_m': diam, 'A_channel_m2': float(area),
            'reservoir_cylinder_m3': float(vol_top),
            'reservoir_frustum_m3': float(vol_cone),
            'neck_m3': float(vol_neck),
            'total_volume_L': float((vol_top+vol_cone+vol_neck)*1000),
            'H_illustrative_m': .20,
            'ideal_speed_at_H_m_s': float(np.sqrt(2*9.81*.20)),
            'ideal_Q_at_H_L_min': float(area*np.sqrt(2*9.81*.20)*60000),
            'warning': 'Assumed internal dimensions, full neck, free outlet. Historical B values are not verified for the new prototype.'}
(DATA/'obliczenia_geometrii.json').write_text(json.dumps(geometry, indent=2, ensure_ascii=False)+'\n', encoding='utf-8')

fig, ax = plt.subplots(figsize=(6.6,4.1))
q = np.linspace(0,5,501)
for b, color, lab in zip(b_fields, ['#145b87','#b4581a'], ['272,0 mT','41,5 mT']):
    ax.plot(q, 4*b*(q/60000)/(np.pi*diam)*1e6, color=color, lw=2, label=lab)
ax.set(xlabel='Przepływ objętościowy Q [L/min]', ylabel='Napięcie modelowe U [µV]',
       title='Obliczenia: D = 10 mm, k = 1, pełny przekrój')
ax.grid(alpha=.22)
ax.legend(title='Scenariusze pola B')
fig.tight_layout()
fig.savefig(FIG/'model_napiecia.pdf')
plt.close(fig)

fig, ax = plt.subplots(figsize=(5.7,5.8))
pts = [(-.5,0),(-.5,4),(-4,12),(-4,20),(4,20),(4,12),(.5,4),(.5,0)]
ax.add_patch(Polygon(pts, closed=False, fill=False, edgecolor='#145b87', lw=2.5))
ax.plot([-4,4],[18.6,18.6], color='#4795b8', lw=1.6, linestyle='--')
ax.text(0,19.1,'swobodna powierzchnia',ha='center',fontsize=12)
ax.annotate('',xy=(-4,21.2),xytext=(4,21.2),arrowprops={'arrowstyle':'<->','color':'#333'})
ax.text(0,21.6,'średnica 8 cm',ha='center')
for lo, hi, lab in [(0,4,'4 cm'),(4,12,'8 cm'),(12,20,'8 cm')]:
    ax.annotate('', xy=(5.3,lo),xytext=(5.3,hi), arrowprops={'arrowstyle':'<->','color':'#333'})
    ax.text(5.65,(hi+lo)/2,lab,va='center')
ax.annotate('',xy=(-.5,-1),xytext=(.5,-1),arrowprops={'arrowstyle':'<->','color':'#333'})
ax.text(0,-2,'średnica 1 cm',ha='center')
ax.text(-5.9,2,'szyjka',va='center')
ax.text(-5.9,8,'stożek\nścięty',va='center')
ax.text(-5.9,16,'walec',va='center')
ax.annotate('',xy=(0,-.5),xytext=(0,2),arrowprops={'arrowstyle':'->','color':'#145b87','lw':1.8})
ax.set(xlim=(-6.4,7.2), ylim=(-3,23), aspect='equal')
ax.axis('off')
fig.savefig(FIG/'lejek_geometria.pdf')
plt.close(fig)

path = DATA/'Flowmeter_Workspace.dwf3work'
if path.exists():
    entries = archive_entries(path)
    rows = []
    sample_tables = []
    for k in range(10):
        info = entries[f'scope0buffer/{k}.info']
        # Metadata: two channels, two 8192-sample lengths, fs double at byte16.
        channels, n0, n1 = struct.unpack_from('<III', info, 0)
        fs = struct.unpack_from('<d', info, 16)[0]
        if (channels, n0, n1) != (2,8192,8192) or fs != 80000.:
            raise ValueError('Unexpected buffer metadata; verify WaveForms export.')
        a = [np.frombuffer(entries[f'scope0buffer/{k}.{c}.data'], dtype='<f8') for c in range(2)]
        for c,x in enumerate(a):
            if len(x)!=8192 or not np.isfinite(x).all():
                raise ValueError('Invalid data')
            rows.append([k,c+1,len(x),fs,float(np.mean(x)),float(np.median(x)),
                         float(np.std(x,ddof=1)),float(np.min(x)),float(np.max(x))])
        sample_tables.append(np.column_stack([np.arange(8192)/fs,*a]))
    with (DATA/'statystyki_archiwum.csv').open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f)
        w.writerow(['buffer','channel','N','fs_Hz','mean_V','median_V','sample_sd_V','min_V','max_V'])
        w.writerows(rows)
    np.savetxt(DATA/'bufor_0.csv',sample_tables[0],delimiter=',',header='t_s,C1_V,C2_V',comments='',fmt='%.10g')
    t,c1,c2=sample_tables[0].T
    fig,axes=plt.subplots(2,1,figsize=(7,5),sharex=True,gridspec_kw={'height_ratios':[1,1.4]})
    axes[0].plot(t*1000,c1*1000,color='#145b87',lw=.65)
    axes[0].set(ylabel='C1 [mV]',title='Archiwum WaveForms: bufor 0, przypisanie kanałów nieznane')
    axes[1].plot(t*1000,c2,color='#b4581a',lw=.75)
    axes[1].set(xlabel='Czas od pierwszej próbki [ms]',ylabel='C2 [V]')
    for ax in axes: ax.grid(alpha=.20)
    fig.tight_layout()
    fig.savefig(FIG/'archiwum_bufor0.pdf')
    plt.close(fig)
    metrics={}
    for c in [1,2]:
        rr=np.array([r[4:] for r in rows if r[1]==c])
        metrics[f'C{c}']={name:[float(rr[:,j].min()),float(rr[:,j].max())] for j,name in enumerate(['mean_V','median_V','sample_sd_V','min_V','max_V'])}
    report={'source_sha256':hashlib.sha256(path.read_bytes()).hexdigest(), 'buffers':10,'fs_Hz':80000,
            'samples_per_buffer':8192,'duration_N_over_fs_s':.1024,'last_sample_time_s':8191/80000,
            'statistics_ranges':metrics,'scope0buffer_format':'reverse-engineered; check native WaveForms CSV before final submission',
            'interpretation':'No channel mapping, flow values, magnetic phase or trial labels. Not a calibrated flow measurement.'}
    (DATA/'raport_archiwum.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    print(json.dumps(report,ensure_ascii=False,indent=2))
print(json.dumps(geometry,ensure_ascii=False,indent=2))
