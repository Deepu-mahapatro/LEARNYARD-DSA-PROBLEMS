#SINGLE THREATED CPU 

import heapq

class Solution:
    def getOrder(self, tasks):

        # Step 1: Initialize variables
        n = len(tasks)
        current_time = 0
        i = 0
        min_heap = []
        result = []

        # Step 2: Add original indices to tasks
        ordered_tasks = []

        for index, task in enumerate(tasks):
            ordered_tasks.append([task[0], task[1], index])

        # Sort tasks by enqueue time
        ordered_tasks.sort()

        # Step 3: Process tasks
        while i < n or min_heap:

            # Add all tasks that have arrived
            while i < n and ordered_tasks[i][0] <= current_time:

                enqueue_time, processing_time, original_index = ordered_tasks[i]

                heapq.heappush(
                    min_heap,
                    (processing_time, original_index)
                )

                i += 1

            # Step 4: If no task is available, move time forward
            if not min_heap:
                current_time = ordered_tasks[i][0]
                continue

            # Step 5: Select the task with shortest processing time
            processing_time, original_index = heapq.heappop(min_heap)

            # Store original task index
            result.append(original_index)

            # Update CPU time
            current_time += processing_time

        # Step 6: Return processing order
        return result


# -------------------------------
# VS Code Testing
# -------------------------------

tasks = [[1, 2], [2, 4], [3, 2], [4, 1]]

solution = Solution()

answer = solution.getOrder(tasks)

print(answer)

# Output: [0, 2, 3, 1]