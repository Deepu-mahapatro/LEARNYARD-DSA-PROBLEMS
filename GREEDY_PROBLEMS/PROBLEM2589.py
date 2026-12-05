#MINIMUM TIME TO COMPLETE ALL TASKS 

from typing import List
class Solution:
    def findMinimumTime(self, tasks: List[List[int]]) -> int:

        # Sort tasks based on their ending time
        tasks.sort(key=lambda x: x[1])

        # Find the maximum ending time
        max_time = max(task[1] for task in tasks)

        # Track whether the computer is ON or OFF
        # 0 = OFF, 1 = ON
        running = [0] * (max_time + 1)

        # Store the total number of active seconds
        ans = 0

        for start, end, duration in tasks:

            # Reuse already activated time slots
            duration -= sum(running[start:end + 1])

            # Activate remaining slots from right to left
            for time in range(end, start - 1, -1):

                # Stop if the task is completed
                if duration <= 0:
                    break

                # Activate only unused time slots
                if running[time] == 0:
                    running[time] = 1
                    duration -= 1
                    ans += 1

        return ans


# Driver code for VS Code
if __name__ == "__main__":

    tasks = [[1, 3, 2], [2, 5, 3], [5, 6, 2]]

    obj = Solution()

    print("Minimum Time:", obj.findMinimumTime(tasks))