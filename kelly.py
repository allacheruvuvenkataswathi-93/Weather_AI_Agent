def kelly_criterion(probability, odds):
    """
    Kelly Criterion Formula
    probability: float (0 to 1)
    odds: decimal odds (e.g. 2.0)
    """

    b = odds - 1
    p = probability
    q = 1 - p

    kelly = (b * p - q) / b

    if kelly < 0:
        kelly = 0

    return round(kelly * 100, 2)