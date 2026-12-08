class Match:
    def __init__(self, team1, team2, score1, score2):
        if score1 < 0 or score2 < 0:
            raise ValueError("Score can not be negative.")
        self.team1 = team1
        self.team2 = team2
        self.score1 = score1
        self.score2 = score2

    def winner(self):
        if self.score1 > self.score2:
            return self.team1
        if self.score2 > self.score1:
            return self.team2
        return None


class Tournament:
    def __init__(self):
        self.teams = []
        self.standings = {}

    def add_team(self, name):
        if name in self.teams:
            raise ValueError(f"Team {name} is already registered.")
        self.teams.append(name)
        self.standings[name] = 0

    def generate_schedule(self):
        schedule = []
        for i in range(len(self.teams)):
            for j in range(i + 1, len(self.teams)):
                schedule.append((self.teams[i], self.teams[j]))
        return schedule

    def record_match(self, team1, team2, score1, score2):
        if team1 not in self.standings or team2 not in self.standings:
            raise ValueError("Both teams must be registered first.")
        match = Match(team1, team2, score1, score2)
        w = match.winner()
        if w is None:
            self.standings[team1] += 1
            self.standings[team2] += 1
        else:
            self.standings[w] += 3

    def ranked_standings(self):
        return sorted(self.standings.items(), key=lambda x: x[1], reverse=True)