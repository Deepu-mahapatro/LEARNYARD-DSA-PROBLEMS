#TOP K FREQUENT ELEMENTS


class Solution:

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        # Step 1: Initialize the frequency hash map
        freq = {}

        # Step 2: Count the frequency of each element
        for num in nums:
            freq[num] = freq.get(num, 0) + 1

        # Step 3: Sort elements based on their frequency
        # key=freq.get uses the frequency as the sorting key
        # reverse=True sorts from highest frequency to lowest
        elements = sorted(freq, key=freq.get, reverse=True)

        # Step 4: Return the first k most frequent elements
        return elements[:k]


# Main function for VS Code execution
if __name__ == "__main__":

    nums = [1, 1, 1, 2, 2, 3]
    k = 2

    obj = Solution()

    answer = obj.topKFrequent(nums, k)

    print("Top K Frequent Elements:", answer)
