class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        order = sorted(stones)
        if len(order) == 1:
            return order[0]
        for i in range(len(order) - 1):
            max = len(order) - 1
            newElem = order[max] - order[max - 1]
            order.pop(max)
            order.pop(max - 1)
            order.append(newElem)
            order = sorted(order)
            if len(order) == 1:
                return order[0]