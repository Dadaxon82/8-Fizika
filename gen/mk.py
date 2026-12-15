"""Mavzu yozuvi yordamchilari: mazmun fayllari (m1–m4) shu funksiyalar orqali yoziladi."""


def C(title, text, cls="info"):
    """Ajratilgan izoh bloki (callout)."""
    return f'<div class="callout {cls}"><b>{title}</b>{text}</div>'


def T(dars, title, short, goal, outcomes, terms, theory, examples, mistakes, quiz, questions, sim=None, phet=()):
    """Bitta mavzu: dars — taqvim-mavzu rejadagi dars raqami (interaktiv/dars{dars}.html)."""
    assert len(quiz) >= 5 and all(len(q) == 4 for q in quiz), title
    return dict(dars=dars, title=title, short=short, goal=goal, outcomes=outcomes, terms=terms, theory=theory,
                examples=examples, mistakes=mistakes, quiz=quiz, questions=questions, sim=sim, phet=list(phet))
