#COURSE SCHEDULE III


import heapq
from typing import List


class Solution:
    def scheduleCourse(self, courses: List[List[int]]) -> int:

        max_heap = []
        current_time = 0

        # Step 1: Sort courses by deadline
        courses.sort(key=lambda x: x[1])

        # Step 2: Process each course
        for course in courses:

            duration = course[0]
            last_day = course[1]

            # Step 3: Add course duration to current time
            current_time += duration

            # Step 4: Push negative duration into Max Heap
            heapq.heappush(max_heap, -duration)

            # Step 5: Check if we exceeded the deadline
            if current_time > last_day:

                # Remove the longest-duration course
                longest = -heapq.heappop(max_heap)

                # Update current time
                current_time -= longest

        # Step 6: Return the number of selected courses
        return len(max_heap)


# Driver Code for VS Code
if __name__ == "__main__":

    n = int(input("Enter number of courses: "))

    courses = []

    for i in range(n):
        duration, last_day = map(
            int, input("Enter duration and deadline: ").split()
        )
        courses.append([duration, last_day])

    sol = Solution()

    result = sol.scheduleCourse(courses)

    print("Maximum number of courses:", result)
