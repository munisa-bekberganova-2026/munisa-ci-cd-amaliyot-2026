def baho_hisobla(ball):
    """Ballga qarab baho va izohni qaytaradi."""
    if ball < 0 or ball > 100:
        raise ValueError("Ball 0 dan 100 gacha bo‘lishi kerak")
    if ball >= 86:
        return 5, "A’lo"
    if ball >= 71:
        return 4, "Yaxshi"
    if ball >= 56:
        return 3, "Qoniqarli"
    return 2, "Qoniqarsiz"
