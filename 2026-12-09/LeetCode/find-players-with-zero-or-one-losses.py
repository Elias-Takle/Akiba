from typing import List
from collections import Counter

class Solution:
    def findWinners(self, matches: List[List[int]]) -> List[List[int]]:
        losses = Counter()
        players = set()
        
        for winner, loser in matches:
            players.add(winner)
            players.add(loser)
            losses[loser] += 1
            
        zero_losses = sorted([p for p in players if losses[p] == 0])
        one_loss = sorted([p for p in players if losses[p] == 1])
        
        return [zero_losses, one_loss]