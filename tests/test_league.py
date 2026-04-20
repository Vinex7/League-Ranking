import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from league import LeagueTable

def test_league_ranking():
    lines = [
        "Lions 3, Snakes 3",
        "Tarantulas 1, FC Awesome 0",
        "Lions 1, FC Awesome 1",
        "Tarantulas 3, Snakes 1",
        "Lions 4, Grouches 0"
    ]
    league = LeagueTable()
    league.process_results(lines)
    rankings = league.get_rankings()

    assert rankings[0] == (1, "Tarantulas", 6)
    assert rankings[1] == (2, "Lions", 5)
    assert (3, "FC Awesome", 1) in rankings
    assert (3, "Snakes", 1) in rankings
    assert rankings[-1] == (5, "Grouches", 0)

