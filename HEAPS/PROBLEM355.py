#DESIGN TWITTER 


import heapq


class Twitter:

    def __init__(self):

        # Stores tweets for each user
        self.tweets = {}

        # Stores users followed by each user
        self.following = {}

        # Maintains tweet posting order
        self.timestamp = 0


    def postTweet(self, userId: int, tweetId: int) -> None:

        # Increment timestamp
        self.timestamp += 1

        # Create a tweet list if user doesn't exist
        if userId not in self.tweets:
            self.tweets[userId] = []

        # Store timestamp and tweet ID
        self.tweets[userId].append((self.timestamp, tweetId))


    def getNewsFeed(self, userId: int) -> list[int]:

        # Get the user and all users they follow
        users = self.following.get(userId, set()) | {userId}

        # Create a Max Heap
        max_heap = []

        # Insert the latest tweet of each user
        for user in users:

            if user in self.tweets and self.tweets[user]:

                index = len(self.tweets[user]) - 1

                timestamp, tweet_id = self.tweets[user][index]

                heapq.heappush(
                    max_heap,
                    (-timestamp, tweet_id, user, index)
                )

        # Store the final news feed
        news_feed = []

        # Retrieve the 10 most recent tweets
        while max_heap and len(news_feed) < 10:

            neg_time, tweet_id, user, index = heapq.heappop(max_heap)

            news_feed.append(tweet_id)

            # Move to the previous tweet
            index -= 1

            # Check whether a previous tweet exists
            if index >= 0:

                timestamp, prev_tweet = self.tweets[user][index]

                heapq.heappush(
                    max_heap,
                    (-timestamp, prev_tweet, user, index)
                )

        return news_feed


    def follow(self, followerId: int, followeeId: int) -> None:

        # Create an empty set if follower doesn't exist
        if followerId not in self.following:
            self.following[followerId] = set()

        # Add the followee
        self.following[followerId].add(followeeId)


    def unfollow(self, followerId: int, followeeId: int) -> None:

        # Check whether follower exists
        if followerId in self.following:
            self.following[followerId].discard(followeeId)


# -------------------------------
# Main: Test the Twitter class
# -------------------------------

twitter = Twitter()

# Test Case 1: User 1 posts a tweet
twitter.postTweet(1, 101)

# Test Case 2: User 1 gets their news feed
print(twitter.getNewsFeed(1))
# Output: [101]

# Test Case 3: User 1 follows User 2
twitter.follow(1, 2)

# Test Case 4: User 2 posts tweets
twitter.postTweet(2, 201)
twitter.postTweet(2, 202)

# Test Case 5: User 1 posts another tweet
twitter.postTweet(1, 102)

# Test Case 6: Get User 1's news feed
print(twitter.getNewsFeed(1))
# Output: [102, 202, 201, 101]

# Test Case 7: User 1 unfollows User 2
twitter.unfollow(1, 2)

# Test Case 8: Get User 1's news feed again
print(twitter.getNewsFeed(1))
# Output: [102, 101]
