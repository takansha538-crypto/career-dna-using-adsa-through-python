
def rank_careers(careers):
    return sorted(
        careers,
        key=lambda career: career["match_score"],
        reverse=True
    )
