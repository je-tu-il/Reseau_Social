# -*- coding: utf-8 -*-
"""Pulse Social Network - Gamified Feed & XP Ranking Engine"""
def compute_user_pulse_score(posts_count, likes_received, challenges_done):
    score = (posts_count * 10) + (likes_received * 5) + (challenges_done * 50)
    level = int(score ** 0.5) + 1
    return {
        "total_score": score,
        "current_level": level,
        "badge": "Légende" if level > 15 else "Pionnier" if level > 5 else "Débutant"
    }
