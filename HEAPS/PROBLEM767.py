#REORGANIZE STRING 


import heapq

class Solution:
    def reorganizeString(self, s: str) -> str:

        freq = {}
        max_heap = []
        result = []
        prev = None

        # Step 1: Count character frequencies
        for char in s:

            if char in freq:
                freq[char] += 1
            else:
                freq[char] = 1

        # Step 2: Build Max Heap
        for char in freq:
            heapq.heappush(max_heap, (-freq[char], char))

        # Step 3: Select characters from Max Heap
        while max_heap:

            count, char = heapq.heappop(max_heap)

            # Add selected character to result
            result.append(char)

            # Decrease its remaining frequency
            count += 1

            # Step 4: Push previous character back
            if prev is not None and prev[0] < 0:
                heapq.heappush(max_heap, prev)

            # Store current character temporarily
            prev = (count, char)

        # Step 5: Check whether reorganization is possible
        if len(result) != len(s):
            return ""

        return "".join(result)


# VS Code input
s = input("Enter a string: ")

sol = Solution()
result = sol.reorganizeString(s)

print("Reorganized String:", result)
