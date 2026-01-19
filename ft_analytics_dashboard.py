if __name__ == "__main__":
    print("=== Game Analytics Dashboard ===")
    players = {
        "alice": {
            "score": 2300,
            "achievements_count": 5,
            "active": True
        },
        "bob": {
            "score": 1800,
            "achievements_count": 3,
            "active": True
        },
        "charlie": {
            "score": 2150,
            "achievements_count": 7,
            "active": True
        },
        "diana": {
            "score": 8000,
            "achievements_count": 1,
            "active": False
        },
        "paul": {
            "score": 600,
            "achievements_count": 14,
            "active": False
        },
    }

    print("\n=== List Comprehension Examples ===")
    high_scorers = [player_name for player_name, player_info
                    in players.items() if player_info["score"] > 2000]
    print(f"High scorers (>2000): {high_scorers}")
    scores_doubled = [player_info["score"] * 2 for
                      player_name, player_info in players.items()]
    print(f"Scores doubled: {scores_doubled}")
    active = [player_name for player_name, player_info in
              players.items() if player_info["active"]]
    print(f"Active players: {active}")

    print("\n=== Dict Comprehension Examples ===")
    player_scores = {name: player_info["score"] for
                     name, player_info in players.items()}
    print(f"Player scores: {player_scores}")
    scores_high = {name: infos["score"] for name, infos
                   in players.items() if infos["score"] >= 2000}
    scores_mid = {name: infos["score"] for name, infos in players.items()
                  if infos["score"] > 1400 and infos["score"] < 2000}
    scores_low = {name: infos["score"] for name, infos in players.items()
                  if infos["score"] <= 1400}
    scores = {"high": len(scores_high),
              "medium": len(scores_mid),
              "low": len(scores_low)}
    print(f"Score categories: {scores}")
    player_achievements = {name: infos["achievements_count"] for
                           name, infos in players.items()}
    print(f"Achievement counts: {player_achievements}")

    print("\n=== Set Comprehension Examples ===")
    player_names = ["alice", "bob", "charlie", "alice", "diana"]
    unique_players = {player for player in player_names}
    print(f"Unique PLayers: {unique_players}")

    achievements = ["first_kill", "level_10", "boss_slayer",
                    "first_kill", "level_10"]
    unique_achievements = {achievement for achievement in achievements}
    print(f"Unique achievements: {unique_achievements}")

    regions = ["north", "east", "central", "north"]
    active_regions = {region for region in regions}
    print(f"Active regions: {active_regions}")

    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(players)}")
    print(f"Total unique achievements: {len(unique_achievements)}")
    print(f"Average score: {sum(scores_doubled) / 2 / len(scores_doubled)}")

    b_player = max(players, key=lambda name: players[name]["score"])
    print(f"Top performer: {b_player} ({players[b_player]["score"]} "
          f"points, {players[b_player]["achievements_count"]} achievements)")
