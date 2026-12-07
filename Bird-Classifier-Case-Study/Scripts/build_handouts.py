"""Regenerate printable case materials and Markdown copies.
Maintainer use: python Scripts/build_handouts.py --repo-url https://github.com/USER/REPO
Inputs: case_config.json, Data/image_manifest.csv, original case photographs.
Outputs: Hook.pdf/md, Rubric.pdf/md, two Supplemental_Materials PDFs/md.
Text below is editable. The scenario is fictional; numerical examples in readings are synthetic.
"""
from pathlib import Path
import argparse,json
from xml.sax.saxutils import escape
import pandas as pd
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, PageBreak, KeepTogether, Preformatted
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib import colors
from PIL import Image as PILImage
import reportlab
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
font_root=Path(reportlab.__file__).parent/'fonts'
pdfmetrics.registerFont(TTFont('CaseSans',str(font_root/'Vera.ttf')))
pdfmetrics.registerFont(TTFont('CaseSansBold',str(font_root/'VeraBd.ttf')))
pdfmetrics.registerFontFamily('CaseSans',normal='CaseSans',bold='CaseSansBold',italic='CaseSans',boldItalic='CaseSansBold')
ROOT=Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser();parser.add_argument('--repo-url');args=parser.parse_args()
config=json.loads((ROOT/'case_config.json').read_text())
if args.repo_url:
    if not args.repo_url.startswith('https://github.com/'):raise ValueError('Use the actual HTTPS GitHub repository URL.')
    config['repository_url']=args.repo_url.rstrip('/')
    (ROOT/'case_config.json').write_text(json.dumps(config,indent=2)+'\n')
URL=config['repository_url']
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='CaseTitle',fontName='CaseSansBold',fontSize=22,leading=26,textColor=colors.black,spaceAfter=10))
styles.add(ParagraphStyle(name='CaseSub',fontName='CaseSans',fontSize=10.5,leading=14,textColor=colors.HexColor('#515A61'),spaceAfter=13))
styles.add(ParagraphStyle(name='CaseBody',fontName='CaseSans',fontSize=11.5,leading=16,spaceAfter=9))
styles.add(ParagraphStyle(name='HookBody',parent=styles['CaseBody'],fontSize=12,leading=17))
styles.add(ParagraphStyle(name='CaseHead',fontName='CaseSansBold',fontSize=13,leading=17,textColor=colors.black,spaceBefore=8,spaceAfter=7))
styles.add(ParagraphStyle(name='CaseSmall',fontName='CaseSans',fontSize=9,leading=12,spaceAfter=6,wordWrap='CJK'))
styles.add(ParagraphStyle(name='Cell',fontName='CaseSans',fontSize=10.5,leading=14,spaceAfter=0))
styles.add(ParagraphStyle(name='CodeSmall',fontName='Courier',fontSize=9.5,leading=13))
def p(t,style='CaseBody'):return Paragraph(t,styles[style])
def text(t,style='CaseBody'):return p(escape(t),style)
def heading(t):return text(t,'CaseHead')
def footer(canvas,doc):
    canvas.setFont('CaseSans',8);canvas.setFillColor(colors.HexColor('#666666'))
    canvas.drawString(44,26,'Maggie Parkhurst | DS 4002 | Bird classifier case study')
    canvas.drawRightString(568,26,str(doc.page))
def pdf(path,story):
    SimpleDocTemplate(str(ROOT/path),pagesize=(612,792),leftMargin=44,rightMargin=44,topMargin=40,bottomMargin=43,title=Path(path).stem.replace('_',' '),author='Maggie Parkhurst').build(story,onFirstPage=footer,onLaterPages=footer)
def table(rows,widths,header=True):
    ts=[]
    for i,row in enumerate(rows):
        ts.append([p(escape(str(v)), 'Cell') for v in row])
    t=Table(ts,colWidths=widths,hAlign='LEFT',repeatRows=1 if header else 0)
    commands=[('GRID',(0,0),(-1,-1),0.6,colors.HexColor('#D9D9D9')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),8),('RIGHTPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),8),('BOTTOMPADDING',(0,0),(-1,-1),8)]
    if header:
        commands+=[('BACKGROUND',(0,0),(-1,0),colors.HexColor('#E9EEF2'))]
        for i in range(1,len(rows)):
            if i%2==0:commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#F5F7F9')))
    t.setStyle(TableStyle(commands));return t

hook_paragraphs=[
('Your role','A fictional local nature organization wants to add a bird-identification feature to its educational materials. Its classifier recognizes 12 selected species from photographs. The team reports that it matches the supplied label for a little over three out of five images. The director asks you: is that useful enough, and for which birds?'),
('Your challenge','You are the student analyst advising the organization. Compare the classifier with a simple baseline, look beyond its overall accuracy, and examine the mistakes hidden inside that single number. A system can work well for some species and poorly for others.'),
('Your mission','Produce a short, illustrated recommendation explaining whether and how the organization should use the classifier. Support your decision with the supplied predictions and photographs. You may recommend limited educational use, further validation, or postponing use. Your reasoning matters more than choosing a particular answer.'),
('Your starting point','The repository contains the evaluation photographs, source labels, model and baseline predictions, two short readings, and a starter notebook. No neural-network training or GPU is required. Read the rubric for the detailed tasks and submission criteria.')]
story=[text('Can You Trust This Bird Classifier?','CaseTitle'),text('A decision case for a second-year UVA student','CaseSub')]
# Three unchanged source photographs provide context without showing model answers.
meta=pd.read_csv(ROOT/'Data/image_manifest.csv',dtype={'photo_id':str}).fillna('')
photos=[];photo_credits=[]
for species in ['Northern Cardinal','Great Blue Heron','Eastern Bluebird']:
    row=meta[meta.common_name==species].iloc[0]
    source=ROOT/row.image_path
    with PILImage.open(source) as im:w,h=im.size
    image=Image(str(source),width=w*min(162/w,82/h),height=h*min(162/w,82/h))
    label=p(escape(species),'CaseSmall')
    photos.append([image,label]);photo_credits.append(row)
photo_table=Table([[photos[i][0] for i in range(3)],[photos[i][1] for i in range(3)]],colWidths=[174,174,176]);photo_table.setStyle(TableStyle([('VALIGN',(0,0),(-1,-1),'MIDDLE'),('ALIGN',(0,0),(-1,-1),'CENTER'),('LEFTPADDING',(0,0),(-1,-1),0),('RIGHTPADDING',(0,0),(-1,-1),0)]));story.append(photo_table)
for title,body in hook_paragraphs:story.extend([heading(title),text(body,'HookBody')])
story.append(p('<b>Case repository:</b> <link href="'+URL+'" color="#1F3A5F">'+URL+'</link>','CaseSmall'))
credits='Photographs: '+ '; '.join(f'<link href="{row.photo_url}">{escape(row.attribution)}</link>' for row in photo_credits)+'. Full source and license links: Data/image_credits.csv. Source labels shown; not expert re-identification.'
story.append(p(credits,'CaseSmall'));pdf('Hook.pdf',story)
(ROOT/'Hook.md').write_text('# Can You Trust This Bird Classifier?\n\nA decision case for a second-year UVA student.\n\n'+'\n\n'.join('## '+a+'\n\n'+b for a,b in hook_paragraphs)+'\n\nCase repository: '+URL+'\n\nPhotographs in the PDF retain their original credits and licenses in Data/image_credits.csv. The organization and scenario are fictional.\n')

purpose='Use supplied model predictions to make an evidence-based recommendation. Learn how an overall accuracy score can conceal species-level differences, and communicate what this small evaluation sample can and cannot establish.'
prep='Read Hook.pdf and the two published-source readings identified in Supplemental_Materials/README.md. The two case companion guides are optional support. You should be comfortable loading a CSV and making a basic Python plot. The starter notebook supplies loading, alignment, and plotting scaffolding. No model training is required.'
tasks=[
'Check the supplied files and retain all 119 evaluation photographs. Join by photo_id and confirm that both prediction sets cover the same images. Use the provided class mapping.',
'Calculate each model\'s correct count and overall accuracy. Compare with the fixed baseline and the original 80% project target. Express the improvement in percentage points, not as an ambiguous percent increase.',
'Calculate support and recall for all 12 reference species. Create a confusion matrix with clearly identified reference and prediction axes. Explain one strong result, one weak result, and one recurring misclassification.',
'Inspect two correct and two incorrect predictions. Discuss visible image challenges as possibilities, not proven causes. Retain photographer credit, source, and license information.',
'Write a recommendation for the fictional organization. Explain at least two limitations, including uncertainty in reference labels or sample coverage. Explain observer separation and propose one specific next evaluation.']
submission='Submit a two-page PDF recommendation brief containing the accuracy-comparison figure and confusion matrix, plus an executed notebook and the generated tables/figures. Keep prose concise (roughly 350-500 words, excluding captions and references). The brief should stand on its own for a nontechnical reader. Include the four reviewed photographs in the notebook; they need not all fit in the brief.'
s=[text('Bird Classifier Evaluation Rubric','CaseTitle'),text('Student assignment | Prepared by Maggie Parkhurst | DS 4002','CaseSub'),heading('Why am I doing this?'),text(purpose),heading('Preparation'),text(prep),heading('What am I going to do?')]
for i,t in enumerate(tasks,1):s.append(text(str(i)+'. '+t))
s.extend([heading('What will I submit?'),text(submission),PageBreak(),text('Criteria for a complete submission','CaseTitle'),text('Use this checklist to assess your own work. A missed model-accuracy goal does not mean the case study is incomplete.','CaseSub')])
criteria=[['Category','Meets expectations'],
['Input integrity','Uses all 119 photographs; aligns both models by unique photo_id; retains the supplied labels and prediction rules.'],
['Model comparison','Reports correct counts and accuracy for both models; compares with the baseline and 80% target; states the difference in percentage points.'],
['Species-level evaluation','Reports support and recall for all 12 species. Discusses at least one strong and one weak result with their sample sizes.'],
['Figures','Includes a labeled accuracy comparison and a 12-class confusion matrix. Defines matrix orientation and interprets one error pattern using counts.'],
['Image inspection','Reviews two correct and two incorrect predictions. Gives source credits and licenses; distinguishes observations from claims about model reasoning.'],
['Recommendation','Makes a clear recommendation for educational use, supported by numerical and visual evidence. Addresses at least two limitations and a specific next evaluation.'],
['Reproducibility','Completed notebook runs from top to bottom with relative paths. Figures and tables are in Output/ and agree with the brief.'],
['Communication and sources','Brief is two pages, readable, and written for a nontechnical audience. Defines key terms and cites readings and image sources.']]
s.append(table(criteria,[111,413]));s.extend([Spacer(1,8),heading('How will I know I have succeeded?'),text('Another student should be able to rerun your notebook, reproduce your numbers, and understand why your recommendation follows from the evidence. Adoption, limited use, or postponement can all meet the criteria. Do not delete difficult photographs, tune against these test labels, or claim that these results establish reliable identification of every bird species.'),text('References and assistance: use REFERENCES.md and the photo-level credits. Acknowledge any additional help or tools you use.','CaseSmall')]);pdf('Rubric.pdf',s)
(ROOT/'Rubric.md').write_text('# Bird Classifier Evaluation Rubric\n\n## Why am I doing this?\n\n'+purpose+'\n\n## Preparation\n\n'+prep+'\n\n## What am I going to do?\n\n'+'\n'.join(str(i)+'. '+t for i,t in enumerate(tasks,1))+'\n\n## What will I submit?\n\n'+submission+'\n\n## Criteria\n\n| Category | Meets expectations |\n|---|---|\n'+'\n'.join('| '+a+' | '+b+' |' for a,b in criteria[1:])+'\n\nUse REFERENCES.md and photographer credits. Acknowledge assistance. Different recommendations can meet expectations if supported by evidence.\n')

intro_sections=[
('A headline can hide the mistakes','Imagine a classifier evaluated on ten photographs: nine sparrows and one heron. Predicting sparrow every time gets nine answers right, but never identifies the heron. This is a synthetic illustration, not a result from the bird case. A high overall score can coexist with a complete failure for one species.'),
('Two questions to keep separate','Accuracy asks how many of all the photographs match the supplied reference label. Recall for a particular species asks how many photographs of that reference species the classifier identifies correctly. Report each species\' sample size beside recall: a result based on two photographs carries much less information than one based on many photographs [1].'),
('Why the baseline matters','A classifier needs a comparison. Here the baseline always predicts the species most frequent in the original training data. It is deliberately simple. Beating it shows value beyond that rule, but does not automatically make a system suitable for every educational setting.'),
('Your decision has a context','For an educational worksheet, occasional mistakes might be acceptable if a knowledgeable person checks labels. A stand-alone guide makes a different promise. Your recommendation should connect the observed errors to the proposed use, rather than treating a target percentage as the entire decision.'),
('What the photographs cannot prove','A dark or distant image may help explain why a task is difficult, but looking at it does not prove which feature drove the model. Reference labels can also be wrong. In this case, treat the labels as community identifications and keep observations separate from causal explanations.'),
('Read next','Use the technical guide to construct the matrix and calculate species-level recall. Then consult the published Google explainer [1] for more examples of choosing evaluation metrics. The case asks you to evaluate fixed predictions, not to train until you obtain a preferred number.')]
styles['CaseBody'].fontSize=11
styles['CaseBody'].leading=14
styles['CaseBody'].spaceAfter=7
s=[text('Why Accuracy Is Not Enough','CaseTitle'),text('Companion reading 1 | Original case-study explainer','CaseSub')]
for title,body in intro_sections:s.extend([heading(title),text(body)])
s.extend([text('[1] Google, "Classification: Accuracy, recall, precision, and related metrics," Machine Learning Crash Course. Accessed Dec. 5, 2026.','CaseSmall'),p('<link href="https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall">Published source and further reading</link>','CaseSmall')]);pdf('Supplemental_Materials/01_Why_Accuracy_Is_Not_Enough.pdf',s)
(ROOT/'Supplemental_Materials/01_Why_Accuracy_Is_Not_Enough.md').write_text('# Why Accuracy Is Not Enough\n\nOriginal companion reading for this case.\n\n'+'\n\n'.join('## '+a+'\n\n'+b for a,b in intro_sections)+'\n\n[1] Google ML Crash Course: https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall\n')

technical=[
('1. Match records before scoring','Join predictions and labels by photo_id, with one-to-one validation. Do not assume their row order is identical. A prediction is correct when its predicted class equals the supplied reference class. Accuracy is the number correct divided by the number evaluated.'),
('2. Read a confusion matrix','Rows represent reference classes and columns represent predicted classes. The diagonal contains matches; off-diagonal cells contain errors. For example, a cell in the heron row and sparrow column counts reference herons predicted as sparrows. This is the orientation used by scikit-learn [2].'),
('3. Compute recall from rows','For species i, divide the diagonal entry C[i,i] by the sum of row i. The row sum is the reference support. Include all 12 classes even if the model never predicts a particular class. A zero-support row has undefined recall; it should not be silently interpreted as zero. All 12 reference species are present in this case.'),
('4. Preserve a consistent class order','Use classes.csv, ordered by class_index, for both axes. Otherwise a mislabeled axis can create a convincing but incorrect figure. The minimal synthetic example below illustrates the API; it does not use case data or provide the case answers.'),
('5. Interpret before recommending','Inspect which reference classes are confused and how much evidence each row contains. Compare both models on the same images. The final prediction files do not contain confidence scores. More data from new observers would strengthen a future evaluation; adjusting a model until this test set looks good would weaken that claim.')]
s=[text('From Predictions to a Confusion Matrix','CaseTitle'),text('Companion reading 2 | Technical guide with a synthetic example','CaseSub')]
for title,body in technical[:4]:s.extend([heading(title),text(body)])
example='from sklearn.metrics import confusion_matrix\nreference = [0, 0, 1, 1]  # Synthetic example only\npredicted = [0, 1, 1, 1]\nC = confusion_matrix(reference, predicted, labels=[0, 1])\n# C is [[1, 1], [0, 2]]; rows are reference classes.'
s.append(Preformatted(example,styles['CodeSmall']));s.extend([heading(technical[4][0]),text(technical[4][1]),text('[2] scikit-learn developers, "confusion_matrix," scikit-learn documentation. Accessed Dec. 5, 2026.','CaseSmall'),p('<link href="https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html">Published technical documentation</link>','CaseSmall')]);pdf('Supplemental_Materials/02_Technical_Guide.pdf',s)
(ROOT/'Supplemental_Materials/02_Technical_Guide.md').write_text('# From Predictions to a Confusion Matrix\n\nOriginal companion technical reading; example numbers are synthetic.\n\n'+'\n\n'.join('## '+a+'\n\n'+b for a,b in technical[:4])+'\n\n```python\n'+example+'\n```\n\n## '+technical[4][0]+'\n\n'+technical[4][1]+'\n\n[2] scikit-learn: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.confusion_matrix.html\n')
print('Generated Hook, Rubric, and two companion readings as PDF and Markdown.')
