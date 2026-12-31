from collections import defaultdict
def tally(rows):
    table = ["Team                           | MP |  W |  D |  L |  P"]
    wins = defaultdict(int)
    draws = defaultdict(int)
    losses = defaultdict(int)
    for row in rows:
        team_1, team_2, outcome = row.split(";")
        for team in (team_1, team_2):
            wins[team] += 0
            draws[team] += 0
            losses[team] += 0
        if outcome == "win":
            wins[team_1] += 1
            losses[team_2] += 1
        elif outcome == "draw":
            draws[team_1] += 1
            draws[team_2] += 1
        else:
            wins[team_2] += 1
            losses[team_1] += 1
    standings = []
    for team in wins:
        mp = wins[team] + draws[team] + losses[team]
        pts = wins[team] * 3 + draws[team]
        standings.append((team, mp, wins[team], draws[team], losses[team], pts))
    standings.sort(key=lambda x: (-x[5], x[0]))
    for team, mp, win, draw, loss, pts in standings:
        table.append(f"{team: <31}| {mp: >2} | {win:>2} | {draw: >2} | {loss: >2} | {pts: >2}")
    return table