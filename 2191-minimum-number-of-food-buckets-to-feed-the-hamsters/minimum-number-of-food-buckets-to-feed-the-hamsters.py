class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        food = set()
        if hamsters[0] == 'H':
            if len(hamsters) == 1 or hamsters[1] == 'H':
                return -1
            else:
                food.add(1)
        for i in range(1, len(hamsters)):
            if hamsters[i] == 'H':
                if i - 1 in food:
                    continue
                if i + 1 == len(hamsters):
                    if hamsters[i - 1] == '.':
                        food.add(i - 1)
                        continue
                    else:
                        return -1
                if hamsters[i + 1] == '.':
                    food.add(i + 1)
                    continue
                if hamsters[i - 1] == '.':
                    food.add(i - 1)
                    continue
                return -1
        
        return len(food)


        