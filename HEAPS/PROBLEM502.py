#IPO


import heapq

class Solution:
    def findMaximizedCapital(self, k, w, profits, capital):

        # Max Heap for storing affordable project profits
        max_heap = []

        # Store projects as (required_capital, profit)
        projects = []

        for i in range(len(capital)):
            projects.append((capital[i], profits[i]))

        # Sort projects by required capital
        projects.sort(reverse=True)

        # Select at most k projects
        for _ in range(k):

            # Move all affordable projects into Max Heap
            while projects and projects[-1][0] <= w:

                required_capital, profit = projects.pop()

                heapq.heappush(max_heap, -profit)

            # Stop if no affordable project exists
            if not max_heap:
                break

            # Select the project with maximum profit
            max_profit = -heapq.heappop(max_heap)

            # Update current capital
            w += max_profit

        return w


# Driver Code
if __name__ == "__main__":

    k = 2
    w = 0

    profits = [1, 2, 3]
    capital = [0, 1, 1]

    sol = Solution()

    result = sol.findMaximizedCapital(k, w, profits, capital)

    print("Maximum Capital:", result)
