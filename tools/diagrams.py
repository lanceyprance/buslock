"""Draw the notes diagrams as SVG into img/NN/.

Your Business Law notes are typed text, not slides, so there's nothing to crop.
These diagrams take the place of slide snippets. Edit the text here and re-run:

    python3 tools/diagrams.py
"""
import os, html

C = {  # fill, stroke
    'blue': ('#dbeafe', '#2563eb'), 'green': ('#dcfce7', '#16a34a'), 'amber': ('#fef3c7', '#d97706'),
    'red': ('#fee2e2', '#dc2626'), 'purple': ('#ede9fe', '#7c3aed'), 'gray': ('#f3f4f6', '#6b7280'),
    'teal': ('#ccfbf1', '#0d9488'),
}
INK = '#1f2937'


class D:
    def __init__(self, w, h, title=None):
        self.w, self.h, self.els, self.boxes = w, h, [], {}
        if title:
            self.text(w / 2, 30, title, 20, bold=True)

    def text(self, x, y, s, size=14, bold=False, anchor='middle', color=INK, italic=False):
        self.els.append(f'<text x="{x:.0f}" y="{y:.0f}" font-size="{size}" text-anchor="{anchor}" fill="{color}"'
                        f'{" font-weight=\"700\"" if bold else ""}{" font-style=\"italic\"" if italic else ""}>{html.escape(s)}</text>')

    def box(self, key, x, y, w, h, title, lines=(), color='blue', size=15, lsize=13, align='middle'):
        f, s = C[color]
        self.boxes[key] = (x, y, w, h)
        self.els.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{f}" stroke="{s}" stroke-width="2"/>')
        n = len(lines)
        block = 20 + n * 18
        ty = y + (h - block) / 2 + 16
        tx = x + w / 2 if align == 'middle' else x + 12
        self.text(tx, ty, title, size, bold=True, anchor=align)
        for i, ln in enumerate(lines):
            self.text(tx, ty + 22 + i * 18, ln, lsize, anchor=align)

    def _edge(self, key, tx, ty):
        x, y, w, h = self.boxes[key]
        cx, cy = x + w / 2, y + h / 2
        dx, dy = tx - cx, ty - cy
        if abs(dx) * h > abs(dy) * w:  # leaves through a side
            return (x + w if dx > 0 else x), cy
        return cx, (y + h if dy > 0 else y)

    def arrow(self, a, b, label=None, color='#374151', dash=False, lx=0, ly=0):
        ax, ay, aw, ah = self.boxes[a]; bx, by, bw, bh = self.boxes[b]
        x1, y1 = self._edge(a, bx + bw / 2, by + bh / 2)
        x2, y2 = self._edge(b, ax + aw / 2, ay + ah / 2)
        self.line(x1, y1, x2, y2, label, color, dash, lx, ly)

    def line(self, x1, y1, x2, y2, label=None, color='#374151', dash=False, lx=0, ly=0):
        d = ' stroke-dasharray="6 5"' if dash else ''
        self.els.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}" stroke="{color}" stroke-width="2.2"{d} marker-end="url(#ah)"/>')
        if label:
            mx, my = (x1 + x2) / 2 + lx, (y1 + y2) / 2 + ly
            if not lx and not ly:  # keep the label off the arrow: above a flat arrow, beside a steep one
                if abs(y2 - y1) < 2:
                    my -= 15
                elif abs(x2 - x1) < 2:
                    mx += len(label) * 3.6 + 12
            self.els.append(f'<rect x="{mx - len(label) * 3.6 - 5:.0f}" y="{my - 13:.0f}" width="{len(label) * 7.2 + 10:.0f}" height="19" rx="4" fill="white" opacity="0.92"/>')
            self.text(mx, my + 1, label, 12.5, bold=True, color='#374151')

    def note(self, x, y, s, size=13, anchor='middle', color='#4b5563', italic=True):
        self.text(x, y, s, size, anchor=anchor, color=color, italic=italic)

    def save(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" '
               f'font-family="Atkinson Hyperlegible, Lexend, Verdana, Arial, sans-serif">'
               f'<defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
               f'<path d="M0,0 L10,5 L0,10 z" fill="#374151"/></marker></defs>'
               f'<rect width="100%" height="100%" fill="white"/>' + ''.join(self.els) + '</svg>')
        open(path, 'w').write(svg)
        print(path)


def chain(d, items, y, h, x0=20, gap=46, labels=None):
    """Boxes left to right with arrows. items: (key, w, title, lines, color)."""
    x = x0
    for i, (k, w, t, ls, c) in enumerate(items):
        d.box(k, x, y, w, h, t, ls, c)
        if i:
            d.arrow(items[i - 1][0], k, labels[i - 1] if labels else None)
        x += w + gap


# ---------------------------------------------------------------- 01 divisions of law
d = D(900, 470, 'Three ways to divide the law')
rows = [('Who is involved?', ('Public law', ['The state vs a person or organisation', 'Constitutional, administrative, criminal,', 'tax, planning, competition'], 'blue'),
                             ('Private law', ['Person vs person or business', 'Contract, tort, property,', 'company law'], 'green')),
        ('Who brings the case?', ('Criminal law', ['Behaviour the state controls', 'The STATE prosecutes', 'Result: punishment'], 'red'),
                                 ('Civil law', ['A dispute between parties', 'The INJURED PARTY sues', 'Result: a remedy (damages)'], 'amber')),
        ('What does it do?', ('Substantive law', ['Gives rights, imposes duties', 'and liabilities'], 'purple'),
                             ('Procedural law', ['The process for enforcing', 'the substantive law'], 'gray'))]
for i, (q, a, b) in enumerate(rows):
    y = 55 + i * 138
    d.text(20, y + 66, q, 15, bold=True, anchor='start')
    d.box(f'a{i}', 200, y, 330, 118, a[0], a[1], a[2])
    d.box(f'b{i}', 555, y, 330, 118, b[0], b[1], b[2])
d.save('img/01/divisions.svg')

# ---------------------------------------------------------------- 02 hierarchy of sources
d = D(900, 570, 'Sources of Irish law: which one wins?')
stack = [('eu', 'EU law', ['Primacy over national law in EU areas', 'Direct effect (Van Gend en Loos)'], 'purple'),
         ('con', 'The Constitution (Bunreacht na hÉireann, 1937)', ['Superior to legislation and common law', 'Courts strike down laws that conflict'], 'blue'),
         ('pri', 'Primary legislation: Acts of the Oireachtas', ['Principles and policies'], 'green'),
         ('sec', 'Secondary legislation: SIs, orders, bye-laws', ['Made by a minister under delegated power'], 'teal'),
         ('cl', 'Common law and equity', ['Judge-made law, built by precedent'], 'amber')]
for i, (k, t, ls, c) in enumerate(stack):
    d.box(k, 30, 50 + i * 104, 520, 76, t, ls, c)
    if i:
        d.arrow(stack[i - 1][0], k, 'beats')
d.box('echr', 600, 150, 280, 120, 'ECHR', ['ECHR Act 2003', 'Courts interpret laws in line', 'Not supreme. Highly persuasive'], 'gray')
d.box('int', 600, 300, 280, 120, 'International law', ['Treaties between states', 'Only part of Irish law', 'if the Oireachtas incorporates it'], 'gray')
d.box('soft', 600, 450, 280, 80, 'Other', ['Academic commentary, soft law'], 'gray')
d.save('img/02/hierarchy.svg')

# ---------------------------------------------------------------- 02 separation of powers
d = D(900, 250, 'Separation of powers')
for i, (k, t, ls, c) in enumerate([('l', 'Legislative power', ['The Oireachtas', 'MAKES the law'], 'green'),
                                   ('e', 'Executive power', ['The Government', 'RUNS the state and', 'puts law into effect'], 'blue'),
                                   ('j', 'Judicial power', ['The courts', 'INTERPRET the law,', 'decide disputes'], 'amber')]):
    d.box(k, 25 + i * 295, 55, 260, 140, t, ls, c)
d.note(450, 230, 'Each power checks the others. Courts can strike down Acts that breach the Constitution.')
d.save('img/02/separation.svg')

# ---------------------------------------------------------------- 03 primary to secondary
d = D(900, 300, 'From Act to statutory instrument')
chain(d, [('o', 180, 'Oireachtas', ['Dáil + Seanad', 'pass a Bill'], 'green'),
          ('p', 190, 'President signs', ['Bill becomes an Act', '(primary legislation)'], 'green'),
          ('m', 190, 'Delegated power', ['Act lets a minister or', 'statutory body add detail'], 'teal'),
          ('s', 210, 'Secondary legislation', ['Statutory instruments,', 'orders, bye-laws'], 'teal')], 60, 110, x0=20, gap=27)
d.note(450, 215, 'Then the Act can change: AMENDED by a later Act, or REPEALED by a later Act')
d.note(450, 240, 'or struck down by the courts as unconstitutional.')
d.note(450, 272, 'Research tip: always check the Act has been enacted, and whether it has been amended or repealed.', 13, color='#b45309')
d.save('img/03/primary-secondary.svg')

# ---------------------------------------------------------------- 03 interpretation
d = D(900, 450, 'Statutory interpretation: which rule?')
d.box('lit', 30, 60, 250, 120, 'Literal rule', ['Plain, ordinary meaning', 'Intention of the Oireachtas', 'NOT relied on'], 'blue')
d.box('gold', 330, 60, 250, 120, 'Golden rule', ['Literal meaning gives an', 'ABSURD result? Then use the', 'intention of the Oireachtas'], 'amber')
d.box('mis', 630, 60, 250, 120, 'Mischief rule', ['What gap or "mischief"', 'was the Act passed to fix?', 'Read it to fix that'], 'green')
d.arrow('lit', 'gold', 'absurd?')
d.arrow('gold', 'mis', 'gap?')
d.box('pur', 330, 220, 250, 90, 'Purposive approach', ['What is the Act FOR?', 'EU influence'], 'purple')
d.box('pc', 630, 220, 250, 90, 'Presumption of', ['constitutionality', '(double construction rule)'], 'gray')
d.arrow('gold', 'pur')
d.box('strict', 30, 340, 400, 80, 'Tax law and criminal offences', ['STRICT (literal): Revenue v Doorley'], 'red')
d.box('purp', 470, 340, 410, 80, 'Employment law', ['PURPOSIVE: read it to protect workers'], 'green')
d.save('img/03/interpretation.svg')

# ---------------------------------------------------------------- 04 / 05 court hierarchy
d = D(900, 560, 'The Irish courts: who hears what, and who binds whom')
lv = [('sc', 'Supreme Court', ['Final court of appeal. Leave needed:', 'general public importance or interests of justice'], 'purple'),
      ('ca', 'Court of Appeal', ['Civil appeals from the High Court', 'Criminal appeals: conviction, sentence, point of law'], 'blue'),
      ('hc', 'High Court', ['Big civil claims. Commercial Court list', 'Central Criminal Court (serious crime)'], 'green'),
      ('cc', 'Circuit Court', ['Middle civil claims, jury trials of most crime'], 'amber'),
      ('dc', 'District Court', ['Small claims, minor (summary) offences'], 'gray')]
for i, (k, t, ls, c) in enumerate(lv):
    d.box(k, 40, 50 + i * 104, 480, 78, t, ls, c)
    if i:
        d.arrow(k, lv[i - 1][0], 'appeal')
d.box('scc', 600, 250, 270, 110, 'Special Criminal Court', ['3 judges, NO jury', 'e.g. terrorism, gangland'], 'red')
d.box('bind', 600, 400, 270, 120, 'Precedent', ['Higher courts BIND lower ones', 'Supreme binds all below', 'High binds Circuit + District'], 'gray')
d.els.append('<polyline points="520,297 560,297 560,89 528,89" fill="none" stroke="#7c3aed" stroke-width="2.2" stroke-dasharray="6 5" marker-end="url(#ah)"/>')
d.note(570, 150, 'leapfrog:', 12.5, anchor='start')
d.note(570, 166, 'High → Supreme', 12.5, anchor='start')
d.note(570, 182, '(exceptional)', 12.5, anchor='start')
d.save('img/05/courts.svg')

# ---------------------------------------------------------------- 04 precedent types
d = D(900, 230, 'Four types of precedent')
for i, (k, t, ls, c) in enumerate([('b', 'Binding', ['MUST be followed', 'by lower courts'], 'red'),
                                   ('p', 'Persuasive', ['MAY influence,', 'not binding'], 'amber'),
                                   ('o', 'Original', ['A NEW legal', 'principle'], 'green'),
                                   ('d', 'Declaratory', ['Old law applied', 'to NEW facts'], 'blue')]):
    d.box(k, 20 + i * 220, 55, 200, 120, t, ls, c)
d.note(450, 212, 'Courts follow their own past decisions too (consistency), but may depart in exceptional cases.')
d.save('img/04/precedent-types.svg')

# ---------------------------------------------------------------- 06 EU instruments
d = D(900, 330, 'EU law: primacy, direct effect, and three instruments')
d.box('top', 170, 50, 560, 80, 'EU law has PRIMACY over national law', ['and DIRECT EFFECT: you can rely on it in Irish courts (Van Gend en Loos)'], 'purple')
for i, (k, t, ls, c) in enumerate([('r', 'Regulation', ['Binding in full', 'Directly applicable', 'in every state', 'e.g. GDPR'], 'blue'),
                                   ('dv', 'Directive', ['Binding as to the RESULT', 'Each state passes its', 'own law to do it', 'e.g. Unfair Commercial Practices'], 'green'),
                                   ('de', 'Decision', ['Binding on those', 'it is addressed to', '(a state or a firm)', ''], 'amber')]):
    d.box(k, 20 + i * 295, 170, 270, 140, t, ls, c)
    d.line([250, 450, 650][i], 130, 155 + i * 295, 168)
d.save('img/06/eu-instruments.svg')

# ---------------------------------------------------------------- 07 formation
d = D(900, 420, 'Forming a contract: step by step')
chain(d, [('itt', 190, 'Invitation to treat', ['Ad, shop display', '"Make me an offer"'], 'gray'),
          ('off', 190, 'Offer', ['Clear statement', 'by the OFFEROR'], 'blue'),
          ('acc', 190, 'Acceptance', ['Final, unequivocal,', 'communicated'], 'green'),
          ('con', 190, 'Contract', ['Rights and duties', 'Remedies if broken'], 'purple')], 60, 100, x0=20, gap=30)
d.box('opts', 230, 210, 400, 120, 'After an offer, the OFFEREE can:', ['accept · ask for more information', 'reject · make a COUNTER-OFFER', '(a counter-offer kills the original offer)'], 'amber')
d.arrow('off', 'opts')
d.box('also', 20, 350, 860, 56, 'Also needed: CAPACITY · CONSIDERATION · INTENTION TO CREATE LEGAL RELATIONS', [], 'red')
d.save('img/07/formation.svg')

# ---------------------------------------------------------------- 08 terms vs representations
d = D(900, 430, 'A statement was made. Is it part of the contract?')
d.box('st', 300, 50, 300, 70, 'Statement made before', ['or during negotiations'], 'gray')
d.box('t', 40, 200, 360, 110, 'YES: a TERM (or warranty)', ['Part of the contract', 'Breach → sue for breach of contract', '→ damages'], 'green')
d.box('r', 500, 200, 360, 110, 'NO: a REPRESENTATION', ['Not contractual, not enforceable', 'as a term (e.g. most adverts)', '→ tort: negligence, misrepresentation'], 'amber')
d.arrow('st', 't', 'term?')
d.arrow('st', 'r', 'only induced?')
d.note(450, 345, 'Decide with 5 questions: WHEN was it made? Was it in the WRITING? WHO made it (did they know)?', 13.5, italic=False, color=INK)
d.note(450, 368, 'How CENTRAL was it? Did they say it could be RELIED on?', 13.5, italic=False, color=INK)
d.note(450, 404, 'Bank of Ireland v Smith (1966): advert said land "sown with barley" → a representation, innocent mistake.', 13)
d.save('img/08/statements.svg')

# ---------------------------------------------------------------- 08 implied terms
d = D(900, 270, 'Three ways a term can be IMPLIED (not written down)')
for i, (k, t, ls, c) in enumerate([('f', 'By FACT', ['Parties forgot something', 'Business efficacy test:', 'needed to make the', 'contract work'], 'blue'),
                                   ('l', 'By LAW', ['Statute puts it in', 'e.g. Sale of Goods Acts,', 'Consumer Rights Act 2022', '(quality, skill and care)'], 'green'),
                                   ('cu', 'By CUSTOM', ['Notorious, certain,', 'reasonable, proved by', 'clear evidence, and', 'consistent with the contract'], 'amber')]):
    d.box(k, 20 + i * 295, 55, 270, 170, t, ls, c)
d.note(450, 255, 'Courts imply terms to fill a gap, not to rewrite a bad bargain (freedom of contract).')
d.save('img/08/implied.svg')

# ---------------------------------------------------------------- 09 exclusion clauses
d = D(900, 360, 'Does the exclusion clause protect the business? Three gates')
chain(d, [('g1', 250, '1. Incorporated?', ['Signature', 'Reasonable notice (at the time)', 'Previous course of dealing'], 'blue'),
          ('g2', 250, '2. Covers this breach?', ['Construction of the words', 'CONTRA PROFERENTEM: read', 'against the party relying on it'], 'amber'),
          ('g3', 250, '3. Allowed by statute?', ['Sale of Goods Acts 1893/1980', 'Unfair terms rules (1995)', 'Consumer Rights Act 2022'], 'red')], 60, 140, x0=20, gap=55)
d.box('ok', 610, 250, 270, 70, 'Clause works', ['(all three gates passed)'], 'green')
d.arrow('g3', 'ok')
d.note(300, 280, 'Fail ANY gate → the clause does not protect them.', 14.5, italic=False, color='#b91c1c')
d.note(300, 304, 'The normal law of breach applies.', 13.5)
d.save('img/09/exclusion.svg')

# ---------------------------------------------------------------- 10 negligence
d = D(900, 330, 'Negligence: four links in the chain')
chain(d, [('du', 190, '1. Duty of care', ['Proximity', 'Foreseeability', 'Fair and reasonable'], 'blue'),
          ('br', 190, '2. Breach', ['Below the standard', 'of the REASONABLE', 'person'], 'amber'),
          ('ca', 190, '3. Causation', ['BUT FOR the', 'defendant, would it', 'have happened?'], 'red'),
          ('da', 190, '4. Damage', ['Injury or loss', 'that was reasonably', 'foreseeable'], 'purple')], 60, 130, x0=20, gap=30)
d.note(450, 240, 'Break ANY link and the claim fails. No duty? "You can be as negligent as you like."', 14, italic=False, color=INK)
d.note(450, 270, 'Donoghue v Stevenson (1932): the snail in the bottle. The duty of care is born.')
d.note(450, 300, 'Related: negligent misstatement, professional negligence (auditors, accountants).')
d.save('img/10/negligence.svg')

# ---------------------------------------------------------------- 11 employee vs contractor
d = D(900, 400, 'Employee or independent contractor?')
d.box('e', 30, 55, 400, 260, 'EMPLOYEE', ['Contract OF service', '', 'Employer CONTROLS how, when, where', 'MUTUALITY: must give and do work', 'Cannot send a SUBSTITUTE', 'Fixed wage, no financial risk', 'Employer\'s tools and materials', '', '→ FULL statutory rights'], 'green')
d.box('c', 470, 55, 400, 260, 'INDEPENDENT CONTRACTOR', ['Contract FOR services', '', 'Decides own hours and methods', 'Can subcontract or substitute', 'Takes financial risk, can profit', 'Supplies own equipment', 'Can work for many clients', '', '→ few employment rights'], 'amber')
d.note(450, 350, 'Courts look at the REALITY, not the label: control, bargaining power, substitution, mutuality.', 14, italic=False, color=INK)
d.note(450, 378, 'Gig economy apps live on this line.')
d.save('img/11/service.svg')

# ---------------------------------------------------------------- 12 dismissal
d = D(900, 450, 'Unfair Dismissals Acts 1977–2015: was the dismissal fair?')
d.box('s', 320, 45, 260, 70, 'Employee dismissed', ['Presumed UNFAIR'], 'gray')
d.box('auto', 30, 170, 330, 150, 'Automatically unfair reason?', ['Union membership or lawful strike', 'Ethnicity, religion, politics, age,', 'sexual orientation, Traveller', 'Pregnancy · suing the employer'], 'red')
d.box('fair', 520, 170, 350, 150, 'Fair ground AND fair procedure?', ['Capability / competence', 'Conduct', 'Continuing would break the law', 'Redundancy'], 'green')
d.arrow('s', 'auto', 'check first')
d.arrow('s', 'fair', 'then')
d.box('u', 30, 365, 330, 60, 'UNFAIR', [], 'red')
d.box('f', 520, 365, 350, 60, 'FAIR (both needed)', [], 'green')
d.arrow('auto', 'u', 'yes')
d.arrow('fair', 'f', 'yes')
d.save('img/12/dismissal.svg')

# ---------------------------------------------------------------- 14 three approaches
d = D(900, 330, 'Three approaches to business regulation')
for i, (k, t, ls, c) in enumerate([('h', '1. DIRECT regulation', ['Health and Safety Authority', '', 'Statutory duties', 'Inspection, notices', 'Prosecution'], 'red'),
                                   ('p', '2. SUPERVISED PROFESSIONAL', ['Accountancy bodies + IAASA', '', 'Qualification, licensing', 'Monitoring, discipline', 'Independent oversight'], 'blue'),
                                   ('a', '3. RISK-BASED', ['Anti-money laundering', '', 'Firms check customers', 'and report suspicions', 'Supervisors test controls'], 'purple')]):
    d.box(k, 20 + i * 295, 55, 270, 200, t, ls, c)
d.note(450, 290, 'WHY regulate? Public interest (fix risks, externalities, information gaps) · beware CAPTURE ·', 13.5, italic=False, color=INK)
d.note(450, 312, 'responsive regulation: guide and monitor first, escalate to credible sanctions.', 13.5, italic=False, color=INK)
d.save('img/14/approaches.svg')

# ---------------------------------------------------------------- 14 H&S enforcement ladder
d = D(900, 500, 'Health and safety enforcement: the ladder')
steps = [('g', 'Prevention and guidance', ['HSA explains duties, publishes guidance'], 'green'),
         ('i', 'Inspection and investigation', ['Inspectors can seek information'], 'teal'),
         ('n', 'Improvement or prohibition notice', ['Fix it, or stop the activity'], 'amber'),
         ('sm', 'Summary prosecution: District Court', ['Up to €5,000 per charge and/or 12 months'], 'red'),
         ('ind', 'On indictment: Circuit Court', ['Up to €3 million and/or 2 years'], 'red')]
for i, (k, t, ls, c) in enumerate(steps):
    d.box(k, 30 + i * 80, 50 + i * 86, 520, 66, t, ls, c)
    if i:
        d.arrow(steps[i - 1][0], k)
d.note(30, 480, 'Safety, Health and Welfare at Work Act 2005 (as amended) + General Application Regulations 2007', 13, anchor='start')
d.save('img/14/hs-ladder.svg')

# ---------------------------------------------------------------- 15 oversight
d = D(900, 430, 'Who regulates accountants and auditors?')
d.box('ia', 250, 45, 400, 80, 'IAASA', ['Independent state body. Oversees the PABs'], 'purple')
d.box('pab', 150, 170, 600, 90, 'Prescribed Accountancy Bodies (PABs)', ['ACCA · AIA · Chartered Accountants Ireland · CIMA · CIPFA'], 'blue')
d.box('m', 250, 305, 400, 70, 'Members and firms', ['Only regulated if you are a MEMBER of a PAB'], 'green')
d.arrow('ia', 'pab', 'oversees')
d.arrow('pab', 'm', 'regulate and discipline')
d.note(450, 410, 'Inside Chartered Accountants Ireland: the PSB (governance, since May 2020) → the Professional Standards Department (delivery).', 12.5)
d.save('img/15/oversight.svg')

# ---------------------------------------------------------------- 15 fair process
d = D(900, 300, 'A fair disciplinary process: six steps')
xs = [('1', 'Receive', ['and screen', 'the complaint']), ('2', 'Investigate', ['collect the', "member's response"]),
      ('3', 'Decide', ['is a case', 'warranted?']), ('4', 'Hearing', ['or permitted', 'settlement']),
      ('5', 'Findings', ['reasoned, with', 'proportionate orders']), ('6', 'Appeal', ['or review; judicial', 'review on legality'])]
for i, (k, t, ls) in enumerate(xs):
    x, y = 20 + (i % 3) * 295, 55 + (i // 3) * 125
    d.box(k, x, y, 250, 100, f'{k}. {t}', ls, ['blue', 'blue', 'amber', 'amber', 'green', 'purple'][i])
    if i and i != 3:
        d.arrow(xs[i - 1][0], k)
d.els.append('<polyline points="735,155 735,167 145,167 145,178" fill="none" stroke="#374151" stroke-width="2.2" marker-end="url(#ah)"/>')
d.save('img/15/process.svg')

# ---------------------------------------------------------------- 16 laundering stages
d = D(900, 300, 'The three stages of money laundering')
chain(d, [('p', 260, '1. PLACEMENT', ['Dirty cash goes into an', 'apparently legitimate business'], 'red'),
          ('l', 260, '2. LAYERING', ['Moved business to business', 'to hide where it came from'], 'amber'),
          ('i', 260, '3. INTEGRATION', ['Comes back looking like', 'legitimate business money'], 'green')], 60, 120, x0=20, gap=40)
d.note(450, 230, 'Offence: s.7 Criminal Justice (Money Laundering and Terrorist Financing) Act 2010', 14, italic=False, color=INK)
d.note(450, 258, 'Summary: up to €5,000 and/or 12 months · On indictment: fine and/or up to 14 years')
d.save('img/16/stages.svg')

# ---------------------------------------------------------------- 17 consumer remedies
d = D(900, 450, 'Consumer Rights Act 2022: faulty goods, what can I get?')
chain(d, [('t', 230, 'Within 30 days', ['SHORT-TERM RIGHT', 'to terminate', '→ full refund'], 'green'),
          ('r', 250, 'After 30 days', ['REPAIR or REPLACEMENT', 'Consumer chooses (unless', 'impossible or too costly)'], 'blue'),
          ('f', 270, 'Repair/replace not right?', ['PRICE REDUCTION', '(minor fault), or', 'FINAL RIGHT to terminate'], 'amber')], 60, 130, x0=20, gap=45)
d.box('pres', 20, 230, 860, 70, 'First 12 months: fault PRESUMED to exist at delivery', ['The seller can rebut it, or it may not fit the nature of the goods or the fault'], 'purple')
d.box('cool', 20, 320, 860, 70, 'Bought online? 14-day COOLING-OFF period', ['Cancel for any reason. Full refund plus basic postage; you may pay the return cost'], 'gray')
d.note(450, 425, 'Claim against the RETAILER (your contract is with them), not the manufacturer.', 14, italic=False, color=INK)
d.save('img/17/remedies.svg')

# ---------------------------------------------------------------- 18 data roles
d = D(900, 380, 'Data protection: who is who (GDPR + Data Protection Act 2018)')
d.box('s', 20, 70, 240, 120, 'Data SUBJECT', ['The person the data', 'is about. Their data', 'belongs to THEM'], 'green')
d.box('c', 330, 70, 240, 120, 'Data CONTROLLER', ['The company that', 'decides why and how', 'data is used'], 'blue')
d.box('p', 640, 70, 240, 120, 'Data PROCESSOR', ['Processes data ON', 'BEHALF of the', 'controller'], 'amber')
d.arrow('s', 'c', 'personal data')
d.arrow('c', 'p', 'instructs')
d.box('dpc', 330, 240, 240, 90, 'Data Protection', ['Commission (DPC)', 'enforces in Ireland'], 'purple')
d.arrow('dpc', 'c', 'supervises')
d.note(150, 280, 'Need a lawful ground', 14, italic=False, color=INK)
d.note(150, 300, 'to process: 6 of them', 14, italic=False, color=INK)
d.save('img/18/roles.svg')

# ---------------------------------------------------------------- 19 IRAC
d = D(900, 260, 'IRAC: the shape of every problem answer')
chain(d, [('i', 190, 'I · Issue', ['What legal question', 'does the story raise?'], 'blue'),
          ('r', 190, 'R · Rule', ['The law: Act, case,', 'test (with its name)'], 'purple'),
          ('a', 190, 'A · Apply', ['Walk the facts through', 'each step of the test'], 'amber'),
          ('c', 190, 'C · Conclude', ['Answer the question.', 'Give the remedy'], 'green')], 60, 110, x0=20, gap=30)
d.note(450, 215, 'One IRAC per issue. Most marks are in A: use the facts from the question, step by step.', 14, italic=False, color=INK)
d.save('img/19/irac.svg')
