class Solution:
    def deckRevealedIncreasing(self, deck: list[int]) -> list[int]:
        deck.sort()
        n=len(deck)
        q=deque(range(n))
        ans=[0]*n
        for x in deck:
            idx=q.popleft()
            ans[idx]=x
            if q: q.append(q.popleft())
        return ans