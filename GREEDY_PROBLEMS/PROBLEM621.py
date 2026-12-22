#TASK SCHEDULER 


class Solution:

    def leastInterval(self, tasks: list[str], n: int) -> int:

        # Step 1: Count the frequency of every task
        task_frequency = {}

        for task in tasks:
            task_frequency[task] = task_frequency.get(task, 0) + 1

        # Step 2: Find the maximum frequency
        max_frequency = max(task_frequency.values())

        # Step 3: Count tasks having the maximum frequency
        max_frequency_count = 0

        for frequency in task_frequency.values():

            if frequency == max_frequency:
                max_frequency_count += 1

        # Step 4: Calculate the minimum required intervals
        min_required_intervals = (
            (max_frequency - 1) * (n + 1)
            + max_frequency_count
        )

        # Step 5: Return the minimum possible CPU intervals
        return max(len(tasks), min_required_intervals)


# VS Code Driver Code
tasks = ["A", "A", "A", "B", "B", "B"]
n = 2

solution = Solution()

answer = solution.leastInterval(tasks, n)

print("Minimum CPU Intervals:", answer)
