"""Makes icelandic.docx, a questionnaire for a speaker of Icelandic. What each sentence is for is in icelandic_key.md, which the speaker should not see before answering.

python3 make_icelandic.py"""
import os

from docx import Document
from docx.shared import Cm, Pt

RATE = [("Strákarnir höfðu engu grjóti hent í bílana.", "The boys hadn't thrown any rocks at the cars."),
        ("Hann hefur bókina lofað að lesa.", "He has promised to read the book."),
        ("Ég hef ýmsum ekkert sagt.", "There are various people that I haven't told anything."),
        ("Hún hefur ekkert vitað að hann getur keypt.", "She hasn't known that he can buy anything."),
        ("Pétur hefur engu bréfi lofað að svara.", "Pétur hasn't promised to reply to any letter."),
        ("Ég setti eitrið mörg glös í.", "I put the poison in many glasses."),
        ("Hún hafði ekkert viljað að hann gæti keypt.", "She hadn't wanted him to be able to buy anything."),
        ("Við höfum hverju vitni nokkrar myndir sýnt.", "We have shown every witness some pictures."),
        ("Hann hefur margar bækur lofað að lesa.", "He has promised to read many books."),
        ("Strákarnir höfðu hent engu grjóti í bílana.", "The boys hadn't thrown any rocks at the cars."),
        ("Hún hefur ekkert sagt að hann gæti keypt.", "She hasn't said that he could buy anything."),
        ("Hann las margar bækur ekki.", "There are many books that he didn't read."),
        ("Ég hef ekkert ýmsum sagt.", "There are various people that I haven't told anything."),
        ("Hann hefur margar bækur lofað að lesa ekki.", "There are many books that he has promised not to read."),
        ("Hann las þrjár bækur ekki.", "There are three books that he didn't read.")]
MEAN = [("Hann hefur viljað lesa margar bækur.", "He has wanted to be someone who reads a lot. He had no particular books in mind.", "There are many particular books that he has wanted to read."),
        ("Hann hefur viljað lesa fáar bækur.", "He has wanted to limit his reading to a small number of books.", "There are only a few books that he has wanted to read."),
        ("Ég hef fengið engin stig.", "I have been judged, and I scored zero points.", "I haven't got any points yet, since I haven't been judged yet."),
        ("Ég hef engin stig fengið.", "I have been judged, and I scored zero points.", "I haven't got any points yet, since I haven't been judged yet."),
        ("Hún hafði viljað að hann gæti margt keypt.", "She had wanted him to be able to buy a large number of things, whatever they were.", "There were many particular things that she had wanted him to be able to buy."),
        ("Hún hefur lengi vitað að hann getur keypt margt.", "She has long known that he can buy a large number of things, whatever they are.", "There are many particular things that she has long known that he can buy. She may not know that they are many."),
        ("Við getum engum boðið.", "It is not possible for us to invite anybody.", "We have the option of inviting nobody."),
        ("Hún lofaði engan að kyssa.", "She didn't promise to kiss anybody.", "She promised not to kiss anybody.")]


def table(doc, head, rows, widths):
    t = doc.add_table(rows=1, cols=len(head), style='Table Grid')
    t.autofit = False
    for column, width in zip(t.columns, widths):
        column.width = Cm(width)
    for row in [head] + rows:
        cells = t.rows[0].cells if row is head else t.add_row().cells
        for cell, text, width in zip(cells, row, widths):
            cell.width = Cm(width)
            p = cell.paragraphs[0]
            for i, line in enumerate(text.split('\n')):
                run = p.add_run(('\n' if i else '') + line)
                run.bold = row is head or (i == 0 and '\n' in text)
    mark = t.rows[0]._tr.get_or_add_trPr()                                               # the first row is repeated on the next page
    mark.append(mark.makeelement('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}tblHeader', {}))
    for row in t.rows:
        pr = row._tr.get_or_add_trPr()
        pr.append(pr.makeelement('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}cantSplit', {}))


def main():
    doc = Document()
    for s in doc.sections:
        s.page_width, s.page_height = Cm(21), Cm(29.7)
        s.left_margin = s.right_margin = s.top_margin = s.bottom_margin = Cm(2)
    doc.styles['Normal'].font.name, doc.styles['Normal'].font.size = 'Calibri', Pt(11)
    doc.add_heading('Some questions about Icelandic', 1)
    doc.add_paragraph('Thank you for helping. There are 15 sentences to rate and 8 to interpret. There are no right answers: we would like to know how you use the language yourself, and not what is taught in school. '
                      'Many of the sentences are formal or literary in style. Please do not count that against them. If something else is wrong with a sentence, such as the choice of a word, please correct it and rate the corrected version.')
    doc.add_heading('Part 1. How good are these sentences?', 2)
    doc.add_paragraph('Please rate each sentence with the meaning that is given below it: 5 is fully natural (in a suitable style), 3 is doubtful, and 1 is impossible. If it is good with another meaning only, give it a 1 and write down that meaning.')
    table(doc, ['', 'Sentence, and what it should mean', '1–5', 'Comments'], [[str(i), f'{s}\n‘{m}’', '', ''] for i, (s, m) in enumerate(RATE, 1)], [1, 9.5, 1.5, 5])
    doc.add_page_break()
    doc.add_heading('Part 2. What can these sentences mean?', 2)
    doc.add_paragraph('For each sentence, please say whether it can be used in situation A, and whether it can be used in situation B. The answer can be yes to both, to one of them or to neither.')
    table(doc, ['', 'Sentence and situations', 'A', 'B', 'Comments'], [[str(i), f'{s}\nA: {a}\nB: {b}', '', '', ''] for i, (s, a, b) in enumerate(MEAN, len(RATE) + 1)], [1, 9.5, 1.25, 1.25, 4])
    doc.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'icelandic.docx'))


if __name__ == '__main__':
    main()
