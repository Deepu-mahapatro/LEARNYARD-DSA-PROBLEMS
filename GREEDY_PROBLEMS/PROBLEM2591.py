#DISTRIBUTE MONEY TO MAXIMUM CHILDREN 


class Solution:
    def distMoney(self, money: int, children: int) -> int:

        # Every child must receive at least $1
        if money < children:
            return -1

        # Initially distribute $1 to every child
        money -= children

        # Each child now needs an additional $7 to reach $8
        count = min(money // 7, children)

        # Calculate the remaining money and children
        money -= count * 7
        children -= count

        # Case 1:
        # All children received $8, but extra money remains.
        # Give the extra money to one of those children.
        if children == 0 and money > 0:
            count -= 1

        # Case 2:
        # Only one child remains with $1.
        # Giving the remaining $3 makes exactly $4.
        # Therefore, reduce the number of $8 children by one.
        elif children == 1 and money == 3:
            count -= 1

        # Return the maximum number of children with $8
        return count

# Driver code for VS Code
if __name__ == "__main__":

    money = 20
    children = 3

    obj = Solution()

    result = obj.distMoney(money, children)

    print("Maximum children receiving $8:", result)