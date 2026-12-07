"""Rebuild the two published-source reading excerpts offline.
Run: python Scripts/build_source_readings.py
Input: Supplemental_Materials/source_excerpts.json, a cached licensed snapshot.
Outputs: Source_1_*.pdf/md and Source_2_*.pdf/md in Supplemental_Materials/.
Source attribution, editorial changes, and licensing remain in each handout.
This script never downloads new content or changes student data.
"""
from pathlib import Path
import json
from xml.sax.saxutils import escape
import reportlab
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Preformatted, Spacer, PageBreak

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / 'Supplemental_Materials'
FONT = Path(reportlab.__file__).parent / 'fonts'
pdfmetrics.registerFont(TTFont('SourceSans', str(FONT/'Vera.ttf')))
pdfmetrics.registerFont(TTFont('SourceSansBold', str(FONT/'VeraBd.ttf')))
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name='SourceTitle', fontName='SourceSansBold', fontSize=20, leading=25, spaceAfter=9))
styles.add(ParagraphStyle(name='SourceBody', fontName='SourceSans', fontSize=11, leading=15, spaceAfter=8))
styles.add(ParagraphStyle(name='SourceHeading', fontName='SourceSansBold', fontSize=13, leading=17, spaceBefore=9, spaceAfter=7))
styles.add(ParagraphStyle(name='SourceSmall', fontName='SourceSans', fontSize=9, leading=12, spaceAfter=7, wordWrap='CJK'))
styles.add(ParagraphStyle(name='SourceCode', fontName='Courier', fontSize=9, leading=12, spaceAfter=8))


def p(text, style='SourceBody'):
    return Paragraph(escape(text), styles[style])


def footer(canvas, document):
    canvas.setFont('SourceSans', 8)
    canvas.drawString(44, 25, 'Published-source reading for the bird-classifier case study')
    canvas.drawRightString(568, 25, str(document.page))


for source in json.loads((DEST/'source_excerpts.json').read_text()):
    story = [p(source['title'], 'SourceTitle'), p(source['publisher'], 'SourceHeading'),
             p('Original: '+source['original_title'], 'SourceSmall'),
             Paragraph('<link href="'+source['url']+'">'+escape(source['url'])+'</link>', styles['SourceSmall']),
             p('Retrieved '+source['retrieved']+'. '+source['scope'], 'SourceSmall')]
    md = ['# '+source['title'], source['publisher'], 'Original: '+source['original_title'],
          source['url'], 'Retrieved '+source['retrieved']+'. '+source['scope']]
    if source['filename'].startswith('Source_1'):
        story.append(p(source['license'], 'SourceSmall'))
        md.append(source['license'])
    for block in source['blocks']:
        kind, text = block['kind'], block['text']
        if kind == 'code':
            story.append(Preformatted(text, styles['SourceCode']))
            md.append('```python\n'+text+'\n```')
        else:
            story.append(p(text, 'SourceHeading' if kind=='heading' else 'SourceBody'))
            md.append(('## ' if kind=='heading' else '')+text)
    story += [p('Case connection', 'SourceHeading'), p(source['case_note'])]
    md += ['## Case connection', source['case_note']]
    if source['filename'].startswith('Source_2'):
        story += [PageBreak(), p('Source License', 'SourceTitle'), p(source['license_url'], 'SourceSmall')]
        for paragraph in source['license'].split('\n\n'):
            story.append(p(paragraph, 'SourceSmall'))
        md += ['## Source license', source['license_url'], source['license']]
    SimpleDocTemplate(str(DEST/(source['filename']+'.pdf')), pagesize=(612,792),
                      leftMargin=44,rightMargin=44,topMargin=40,bottomMargin=43,
                      title=source['title'],author=source['publisher']).build(story,onFirstPage=footer,onLaterPages=footer)
    (DEST/(source['filename']+'.md')).write_text('\n\n'.join(md)+'\n')
print('Rebuilt two published-source reading excerpts, with attribution and licenses.')
