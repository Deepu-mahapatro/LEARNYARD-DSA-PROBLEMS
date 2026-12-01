#MINIMUM TIME TO TYPE WORD USING SPECIAL TYPEWRITER


class Solution:
    def minTimeToType(self, word: str) -> int:

        # Pointer starts at character 'a'
        current = 'a'

        # Initialize the total time
        total = 0

        # Traverse each character in the word
        for char in word:

            # Calculate the clockwise distance
            clockwise = abs(ord(char) - ord(current))

            # Calculate the anticlockwise distance
            anticlockwise = 26 - clockwise

            # Choose the minimum movement distance
            total += min(clockwise, anticlockwise)

            # Add 1 second to type the character
            total += 1

            # Update the pointer to the current character
            current = char

        # Return the total time required
        return total


# Create an object of the Solution class
obj = Solution()

# Take the word as input
word = input("Enter a word: ")

# Call the method and display the result
result = obj.minTimeToType(word)

print("Minimum time:", result)
