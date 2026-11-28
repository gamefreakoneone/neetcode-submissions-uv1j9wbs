class Solution:
    def canJump(self, nums: List[int]) -> bool:
        last = len(nums) - 1
        mem = {last : True}

        def dfs(i):
            if i in mem:
                return mem[i]

            for j in range(1 , nums[i]+1):
                nxt = i + j
                if nxt <= last and dfs(nxt):
                    mem[i] = True
                    return True
            mem[i] = False
            return False

        return dfs(0)