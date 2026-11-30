from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools import subset
r=Path(__file__).resolve().parents[1];import os
source=Path(os.environ.get('SEOUL_FONT_SOURCE','/workspace/SEOUL-PET-CARE-CITY-GITHUB-PAGES/public/fonts'))
text=''.join(p.read_text() for p in (r/'src').rglob('*') if p.suffix in ['.jsx','.mjs','.css'])+''.join(p.read_text() for p in (r/'data/processed').glob('*.json'))
text+='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 ,.:;/%−＋×÷↗↑↓—–·()=<>?&!#₩가나다라마바사아자차카타파하'
for old,new,style in [('font-1.ttf','exhibit-regular.ttf','Regular'),('font-3.ttf','exhibit-semibold.ttf','SemiBold'),('font-4.ttf','exhibit-bold.ttf','Bold')]:
 f=TTFont(source/old);opts=subset.Options();sub=subset.Subsetter(options=opts);sub.populate(text=text);sub.subset(f)
 for record in f['name'].names:
  if record.nameID in [1,4,6]:
   name='Seoul Exhibit Sans' if record.nameID==1 else 'SeoulExhibitSans-'+style if record.nameID==6 else 'Seoul Exhibit Sans '+style
   record.string=name.encode(record.getEncoding(),errors='replace')
 f.save(r/'public/fonts'/new)
print('Korean glyph subsets regenerated from licensed full originals.')
