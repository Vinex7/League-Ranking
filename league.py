from collections import defaultdict

class LeagueTable:
    def __init__(self):
        # Dictionary to store team points
        self.table = defaultdict(int)

    def parse_line(self, line: str):
        """
        Parse a single input line like:
        'Lions 3, Snakes 3'
        Returns: (team1, score1, team2, score2)
        """
        team1_part, team2_part = line.split(",")
        team1_tokens = team1_part.strip().rsplit(" ", 1)
        team2_tokens = team2_part.strip().rsplit(" ", 1)

        team1, score1 = team1_tokens[0], int(team1_tokens[1])
        team2, score2 = team2_tokens[0], int(team2_tokens[1])

        return team1, score1, team2, score2

    def update_scores(self, team1, score1, team2, score2):
        """
        Apply league rules:
        - Win = 3 points
        - Draw = 1 point each
        - Loss = 0 points
        """
        if score1 > score2:
            self.table[team1] += 3
        elif score1 < score2:
            self.table[team2] += 3
        else:
            self.table[team1] += 1
            self.table[team2] += 1

    def process_results(self, lines):
        """
        Process all input lines.
        """
        for line in lines:
            team1, score1, team2, score2 = self.parse_line(line)
            self.update_scores(team1, score1, team2, score2)

    def get_rankings(self):
        """
        Return sorted rankings:
        - Sort by points (desc)
        - Alphabetical if tied
        - Ensure rank numbers skip correctly after ties
        """
        sorted_teams = sorted(self.table.items(), key=lambda x: (-x[1], x[0]))

        rankings = []
        prev_points = None
        rank = 0
        for idx, (team, points) in enumerate(sorted_teams, start=1):
            # If points change, update rank to current index
            if points != prev_points:
                rank = idx
            rankings.append((rank, team, points))
            prev_points = points
        return rankings

