# Builds downloads/Linework-Programme-Template.xlsx:  python3 tools/make_template.py downloads/Linework-Programme-Template.xlsx
# then recalculate it (LibreOffice) so the cached values show in previewers.
import datetime as dt, sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import FormulaRule
from openpyxl.workbook.defined_name import DefinedName
from openpyxl.utils import get_column_letter as L
from openpyxl.worksheet.datavalidation import DataValidation

OUT = sys.argv[1]
F = 'Arial'
INK, ACC, SOFT, PAPER, YEL, RED = '1F2B32', '547A96', 'E3ECF2', 'F3F6F8', 'FFF4CC', 'B5483A'
def font(**k): return Font(name=F, size=k.pop('size', 10), **k)
fill = lambda c: PatternFill('solid', fgColor=c)
thin = Side(style='thin', color='DFE5E9')
grid = Border(left=thin, right=thin, top=thin, bottom=thin)

wb = Workbook()

# ---------------------------------------------------------------- How to use
h = wb.active; h.title = 'How to use'
h.sheet_view.showGridLines = False
h.column_dimensions['A'].width = 3; h.column_dimensions['B'].width = 110
lines = [
 ('Project programme template', font(size=18, bold=True, color=INK)),
 ('Free from Linework · lineworkstudio.co.uk', font(size=10, color=ACC)),
 ('', None),
 ('What’s in it', font(size=12, bold=True, color=INK)),
 ('• Architecture (RIBA stages): a programme for a typical architecture job, from first brief to handover, following the stages of the RIBA Plan of Work 2020.', None),
 ('• Design studio (general): a shorter programme for interiors, graphic, brand or product jobs: brief, concept, development and delivery.', None),
 ('• Bank holidays: England and Wales bank holidays, which the programmes skip. Edit the list for Scotland or Northern Ireland.', None),
 ('', None),
 ('How to use it', font(size=12, bold=True, color=INK)),
 ('1. Type your project name and start date at the top of a programme sheet.', None),
 ('2. Change the tasks, who does them and how many working days each takes. Use 0 days for a milestone (a single date, shown as ◆).', None),
 ('3. Start and Finish dates work themselves out: each task starts the working day after everything above it has finished, skipping weekends and bank holidays.', None),
 ('4. To fix a date (a client meeting, a planning committee), type it over the Start cell. Everything below moves with it.', None),
 ('5. The week grid shows how many working days each task takes in each week. The table underneath adds them up per person, and turns red if someone is booked for more days than the week has.', None),
 ('6. Insert rows inside a table to add tasks (insert, then copy the row above into the new row so it keeps its formulas).', None),
 ('', None),
 ('Key', font(size=12, bold=True, color=INK)),
 ('Yellow cells are yours to type in. White cells calculate themselves.', None),
 ('', None),
 ('The durations are examples only. Planning periods are typical statutory targets in England (8 weeks for most applications, 13 for major ones); pre-application response times vary by council.', font(size=10, italic=True, color='6B7B85')),
 ('', None),
 ('One job in a spreadsheet is fine. Ten jobs and a whole team is where it gets hard.', font(size=12, bold=True, color=INK)),
 ('Linework plans every job in half days, shows every person across every job (with over-booked weeks in red), and tells you which fees are burning too fast. One-off licence, no subscription: lineworkstudio.co.uk', None),
 ('', None),
 ('RIBA and the RIBA Plan of Work are owned by the Royal Institute of British Architects. This template is not produced or endorsed by the RIBA.', font(size=9, italic=True, color='6B7B85')),
]
for i, (t, f) in enumerate(lines, start=2):
    c = h.cell(row=i, column=2, value=t); c.font = f or font(color='4A5A64'); c.alignment = Alignment(wrap_text=True, vertical='top')
h['B19'].fill = fill(YEL)
h['B24'].hyperlink = 'https://lineworkstudio.co.uk/'
h['B3'].hyperlink = 'https://lineworkstudio.co.uk/free-programme-template/'

# ---------------------------------------------------------------- Bank holidays
b = wb.create_sheet('Bank holidays')
b.column_dimensions['A'].width = 14; b.column_dimensions['B'].width = 34
b['A1'], b['B1'] = 'Date', 'Bank holiday (England and Wales)'
for c in (b['A1'], b['B1']): c.font = font(bold=True, color='FFFFFF'); c.fill = fill(INK)
BH = [('2026-01-01', 'New Year’s Day'), ('2026-04-03', 'Good Friday'), ('2026-04-06', 'Easter Monday'), ('2026-05-04', 'Early May bank holiday'),
      ('2026-05-25', 'Spring bank holiday'), ('2026-08-31', 'Summer bank holiday'), ('2026-12-25', 'Christmas Day'), ('2026-12-28', 'Boxing Day (substitute day)'),
      ('2027-01-01', 'New Year’s Day'), ('2027-03-26', 'Good Friday'), ('2027-03-29', 'Easter Monday'), ('2027-05-03', 'Early May bank holiday'),
      ('2027-05-31', 'Spring bank holiday'), ('2027-08-30', 'Summer bank holiday'), ('2027-12-27', 'Christmas Day (substitute day)'), ('2027-12-28', 'Boxing Day (substitute day)'),
      ('2028-01-03', 'New Year’s Day (substitute day)'), ('2028-04-14', 'Good Friday'), ('2028-04-17', 'Easter Monday'), ('2028-05-01', 'Early May bank holiday'),
      ('2028-05-29', 'Spring bank holiday'), ('2028-08-28', 'Summer bank holiday'), ('2028-12-25', 'Christmas Day'), ('2028-12-26', 'Boxing Day')]
for i, (d, n) in enumerate(BH, start=2):
    b.cell(row=i, column=1, value=dt.date.fromisoformat(d)).number_format = 'ddd dd mmm yyyy'
    b.cell(row=i, column=2, value=n)
for r in range(2, 61):
    for c in (1, 2):
        cell = b.cell(row=r, column=c); cell.fill = fill(YEL); cell.font = font(); cell.border = grid
        if c == 1: cell.number_format = 'ddd dd mmm yyyy'
b['D2'] = 'Add your office closures (for example the days between Christmas and New Year) in the empty rows. Check dates at gov.uk/bank-holidays: 2028 follows the usual pattern and may change.'
b['D2'].font = font(italic=True, color='6B7B85'); b['D2'].alignment = Alignment(wrap_text=True, vertical='top'); b.column_dimensions['D'].width = 60
b.freeze_panes = 'A2'
wb.defined_names['Holidays'] = DefinedName('Holidays', attr_text="'Bank holidays'!$A$2:$A$60")

# ---------------------------------------------------------------- Programme sheets
def programme(title, sheet_title, start, tasks, people, weeks, extra_rows=8):
    s = wb.create_sheet(sheet_title)
    s.sheet_view.showGridLines = False
    widths = {'A': 24, 'B': 44, 'C': 18, 'D': 12, 'E': 9, 'F': 12}
    for k, v in widths.items(): s.column_dimensions[k].width = v
    W0 = 7  # first week column (G)
    for w in range(weeks): s.column_dimensions[L(W0 + w)].width = 5.2
    s['A1'] = title; s['A1'].font = font(size=16, bold=True, color=INK)
    s['A2'] = 'Project'; s['B2'] = 'Your project name'
    s['A3'] = 'Start date'; s['B3'] = start; s['B3'].number_format = 'ddd dd mmm yyyy'
    for c in ('B2', 'B3'): s[c].fill = fill(YEL); s[c].font = font(bold=True); s[c].border = grid; s[c].alignment = Alignment(horizontal='left')
    for c in ('A2', 'A3'): s[c].font = font(bold=True, color='4A5A64')
    s['C2'] = 'Yellow cells: type your own. White cells work themselves out. 0 days = milestone (◆).'
    s['C2'].font = font(italic=True, color='6B7B85')
    s['C3'] = '=IF(COUNT(F6:F%d)=0,"","Finishes "&TEXT(MAX(F6:F%d),"ddd dd mmm yyyy")&"  ·  "&NETWORKDAYS(B3,MAX(F6:F%d),Holidays)&" working days")' % ((5 + len(tasks) + extra_rows,) * 3)
    s['C3'].font = font(bold=True, color=ACC)
    hdr = ['Stage', 'Task', 'Who', 'Start', 'Days', 'Finish']
    for i, t in enumerate(hdr, start=1):
        c = s.cell(row=5, column=i, value=t); c.font = font(bold=True, color='FFFFFF'); c.fill = fill(INK); c.alignment = Alignment(vertical='center')
    s.cell(row=4, column=W0 - 1, value='Week').font = font(size=8, color='6B7B85')
    s.cell(row=4, column=W0 - 1).alignment = Alignment(horizontal='right')
    for w in range(weeks):
        col = L(W0 + w)
        n = s.cell(row=4, column=W0 + w, value=w + 1); n.font = font(size=8, color='6B7B85'); n.alignment = Alignment(horizontal='center')
        c = s.cell(row=5, column=W0 + w, value='=$B$3-WEEKDAY($B$3,3)' if w == 0 else '=%s5+7' % L(W0 + w - 1))
        c.number_format = 'dd mmm'; c.font = font(size=8, bold=True, color='FFFFFF'); c.fill = fill(INK)
        c.alignment = Alignment(text_rotation=90, horizontal='center')
    s.row_dimensions[5].height = 44
    first, last = 6, 6 + len(tasks) + extra_rows - 1
    stage_shade = False; prev_stage = None
    rows = tasks + [('', '', '', None)] * extra_rows
    for i, (stage, task, who, days) in enumerate(rows):
        r = first + i
        if stage and stage != prev_stage: stage_shade = not stage_shade; prev_stage = stage
        s.cell(row=r, column=1, value=stage or None)
        s.cell(row=r, column=2, value=task or None)
        s.cell(row=r, column=3, value=who or None)
        s.cell(row=r, column=5, value=days)
        if r == first:
            s.cell(row=r, column=4, value='=IF(B{r}="","",WORKDAY($B$3-1,1,Holidays))'.format(r=r))
        else:
            s.cell(row=r, column=4, value='=IF(B{r}="","",IF(COUNT($F${f}:F{p})=0,WORKDAY($B$3-1,1,Holidays),IF(N(E{r})=0,MAX($F${f}:F{p}),WORKDAY(MAX($F${f}:F{p}),1,Holidays))))'.format(r=r, f=first, p=r - 1))
        s.cell(row=r, column=6, value='=IF(B{r}="","",IF(N(E{r})=0,D{r},WORKDAY(D{r},E{r}-1,Holidays)))'.format(r=r))
        for c in range(1, 7):
            cell = s.cell(row=r, column=c); cell.border = grid; cell.font = font(bold=(c == 1), color=INK if c != 1 else ACC)
            cell.alignment = Alignment(vertical='center', wrap_text=(c == 2))
            if c in (1, 2, 3, 5): cell.fill = fill(YEL)
        s.cell(row=r, column=4).number_format = 'ddd dd/mm/yy'; s.cell(row=r, column=6).number_format = 'ddd dd/mm/yy'
        s.cell(row=r, column=5).alignment = Alignment(horizontal='center', vertical='center')
        for w in range(weeks):
            col = L(W0 + w); cell = s.cell(row=r, column=W0 + w)
            cell.value = ('=IF($B{r}="","",IF(N($E{r})=0,IF(AND($D{r}>={c}$5,$D{r}<{c}$5+7),"◆",""),'
                          'MAX(0,NETWORKDAYS(MAX($D{r},{c}$5),MIN($F{r},{c}$5+4),Holidays))))').format(r=r, c=col)
            cell.number_format = '0;;;@'; cell.alignment = Alignment(horizontal='center', vertical='center')
            cell.font = font(size=8, bold=True, color='FFFFFF'); cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)
            if stage_shade and rows[i][1]: cell.fill = fill(PAPER)
    rng = '%s%d:%s%d' % (L(W0), first, L(W0 + weeks - 1), last)
    tl = '%s%d' % (L(W0), first)
    s.conditional_formatting.add(rng, FormulaRule(formula=['AND(ISNUMBER(%s),%s>0)' % (tl, tl)], fill=fill(ACC), font=Font(name=F, color='FFFFFF', bold=True)))
    s.conditional_formatting.add(rng, FormulaRule(formula=['%s="◆"' % tl], font=Font(name=F, color=RED, bold=True, size=11)))
    dv = DataValidation(type='decimal', operator='between', formula1='0', formula2='2000', allow_blank=True,
                        error='Days must be a number of working days (0 for a milestone).'); s.add_data_validation(dv); dv.add('E%d:E%d' % (first, last))
    # Who's busy
    t = last + 3
    s.cell(row=t, column=1, value='Days booked on this job, per person, per week').font = font(size=12, bold=True, color=INK)
    s.cell(row=t, column=3, value='Type the names exactly as in the Who column. Red = more days than the week has.').font = font(italic=True, color='6B7B85')
    s.cell(row=t + 1, column=1, value='Who').font = font(bold=True, color='FFFFFF'); s.cell(row=t + 1, column=1).fill = fill(INK)
    s.cell(row=t + 1, column=6, value='Total').font = font(bold=True, color='FFFFFF'); s.cell(row=t + 1, column=6).fill = fill(INK)
    for c in range(2, 6): s.cell(row=t + 1, column=c).fill = fill(INK)
    for w in range(weeks):
        c = s.cell(row=t + 1, column=W0 + w, value='=%s5' % L(W0 + w)); c.number_format = 'dd mmm'
        c.font = font(size=8, bold=True, color='FFFFFF'); c.fill = fill(INK); c.alignment = Alignment(text_rotation=90, horizontal='center')
    s.row_dimensions[t + 1].height = 44
    for j, p in enumerate(people + [''] * (4 - len(people))):
        r = t + 2 + j
        cell = s.cell(row=r, column=1, value=p or None); cell.fill = fill(YEL); cell.border = grid; cell.font = font(bold=True)
        tot = s.cell(row=r, column=6, value='=IF(A{r}="","",SUM({a}{r}:{b}{r}))'.format(r=r, a=L(W0), b=L(W0 + weeks - 1)))
        tot.border = grid; tot.font = font(bold=True); tot.number_format = '0" days"'
        for w in range(weeks):
            col = L(W0 + w)
            c = s.cell(row=r, column=W0 + w, value='=IF($A{r}="","",SUMIF($C${f}:$C${l},$A{r},{c}${f}:{c}${l}))'.format(r=r, f=first, l=last, c=col))
            c.number_format = '0;;;@'; c.alignment = Alignment(horizontal='center'); c.font = font(size=8, bold=True); c.border = grid
        brng = '%s%d:%s%d' % (L(W0), r, L(W0 + weeks - 1), r)
    brng = '%s%d:%s%d' % (L(W0), t + 2, L(W0 + weeks - 1), t + 5)
    tl = '%s%d' % (L(W0), t + 2)
    s.conditional_formatting.add(brng, FormulaRule(formula=['AND(ISNUMBER({c}),{c}>NETWORKDAYS({w}$5,{w}$5+4,Holidays))'.format(c=tl, w=L(W0))],
                                                   fill=fill('F2D3CE'), font=Font(name=F, color=RED, bold=True)))
    s.conditional_formatting.add(brng, FormulaRule(formula=['AND(ISNUMBER(%s),%s>0)' % (tl, tl)], fill=fill(SOFT)))
    s.freeze_panes = 'G6'
    s.page_setup.orientation = 'landscape'; s.page_setup.fitToWidth = 1; s.page_setup.fitToHeight = 0
    s.sheet_properties.pageSetUpPr.fitToPage = True
    s.print_title_rows = '4:5'
    return s

RIBA = [
 ('0 Strategic Definition', 'Client briefing meeting', 'Lead designer', 1),
 ('0 Strategic Definition', 'Site visit and appraisal', 'Lead designer', 2),
 ('0 Strategic Definition', 'Fee proposal agreed', 'Client', 0),
 ('1 Preparation and Briefing', 'Measured survey', 'Surveyor', 5),
 ('1 Preparation and Briefing', 'Planning history and constraints check', 'Designer', 2),
 ('1 Preparation and Briefing', 'Project brief and design programme', 'Lead designer', 3),
 ('1 Preparation and Briefing', 'Stage 1 sign-off', 'Client', 0),
 ('2 Concept Design', 'Concept options', 'Designer', 10),
 ('2 Concept Design', 'Client review of options', 'Client', 0),
 ('2 Concept Design', 'Develop the preferred option', 'Designer', 5),
 ('2 Concept Design', 'Pre-application submission', 'Lead designer', 0),
 ('2 Concept Design', 'Pre-application response (varies by council)', 'Planning authority', 30),
 ('3 Spatial Coordination', 'Developed design', 'Designer', 15),
 ('3 Spatial Coordination', 'Consultant coordination', 'Consultants', 5),
 ('3 Spatial Coordination', 'Planning drawings and Design and Access Statement', 'Designer', 10),
 ('3 Spatial Coordination', 'Planning submission', 'Lead designer', 0),
 ('3 Spatial Coordination', 'Planning determination (8 weeks)', 'Planning authority', 40),
 ('3 Spatial Coordination', 'Planning decision', 'Planning authority', 0),
 ('4 Technical Design', 'Building Regulations drawings', 'Designer', 15),
 ('4 Technical Design', 'Specification', 'Lead designer', 5),
 ('4 Technical Design', 'Tender package', 'Designer', 5),
 ('4 Technical Design', 'Tender issue', 'Lead designer', 0),
 ('5 Manufacturing and Construction', 'Tender period', 'Contractor', 20),
 ('5 Manufacturing and Construction', 'Contractor appointed', 'Client', 0),
 ('5 Manufacturing and Construction', 'Construction (example length)', 'Contractor', 60),
 ('6 Handover', 'Practical completion', 'Contractor', 0),
 ('6 Handover', 'Handover and defects review', 'Lead designer', 5),
 ('7 Use', 'Post-occupancy review', 'Lead designer', 1),
]
STUDIO = [
 ('Brief', 'Kick-off meeting and brief', 'Lead designer', 1),
 ('Brief', 'Research and references', 'Designer', 3),
 ('Brief', 'Brief signed off', 'Client', 0),
 ('Concept', 'Concept routes', 'Designer', 5),
 ('Concept', 'Concept presentation', 'Lead designer', 0),
 ('Concept', 'Client feedback', 'Client', 3),
 ('Development', 'Develop the chosen route', 'Designer', 8),
 ('Development', 'Design sign-off', 'Client', 0),
 ('Delivery', 'Detail, artwork or specification', 'Designer', 8),
 ('Delivery', 'Supplier and production checks', 'Lead designer', 2),
 ('Delivery', 'Final files issued', 'Lead designer', 0),
 ('Delivery', 'Production or installation', 'Supplier', 10),
 ('Close', 'Wrap-up and project review', 'Lead designer', 1),
]
start = dt.date(2027, 1, 4)
programme('Project programme: architecture (RIBA stages)', 'Architecture (RIBA stages)', start, RIBA, ['Lead designer', 'Designer'], 56)
programme('Project programme: design studio', 'Design studio (general)', start, STUDIO, ['Lead designer', 'Designer'], 14)
wb.move_sheet('Bank holidays', offset=2)
wb.properties.title = 'Project programme template'; wb.properties.creator = 'Linework (lineworkstudio.co.uk)'
wb.save(OUT)
print('saved', OUT)
