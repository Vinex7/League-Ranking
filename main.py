from league import LeagueTable

if __name__ == "__main__":
    lines = [
        "Lions 3, Snakes 3",
        "Tarantulas 1, FC Awesome 0",
        "Lions 1, FC Awesome 1",
        "Tarantulas 3, Snakes 1",
        "Lions 4, Grouches 0"
    ]

    league = LeagueTable()
    league.process_results(lines)

    for rank, team, points in league.get_rankings():
        suffix = "pt" if points == 1 else "pts"
        print(f"{rank}. {team}, {points} {suffix}")

