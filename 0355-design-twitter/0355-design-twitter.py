# class Twitter:

#     def __init__(self):
#         self. tweetId= tweetID
#         self. userId= userID
#         self.timestamp= timestamp


        

#     def postTweet(self, userId: int, tweetId: int) -> None:
        

#     def getNewsFeed(self, userId: int) -> list[int]:
        

#     def follow(self, followerId: int, followeeId: int) -> None:
        

#     def unfollow(self, followerId: int, followeeId: int) -> None:
        


# Your Twitter object will be instantiated and called as such:
# obj = Twitter()
# obj.postTweet(userId,tweetId)
# param_2 = obj.getNewsFeed(userId)
# obj.follow(followerId,followeeId)
# obj.unfollow(followerId,followeeId)



from collections import defaultdict
import heapq


class Twitter:

    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> list[int]: #O(F + K log F)
        users = self.following[userId] | {userId} #O(F)
        heap = []

        # Add each user's newest tweet to the heap.
        for uid in users: #O(F)
            if self.tweets[uid]:
                idx = len(self.tweets[uid]) - 1
                time, tweet_id = self.tweets[uid][idx]

                heap.append((-time, tweet_id, uid, idx))

        heapq.heapify(heap) #O(F)

        feed = []

        # Extract at most 10 newest tweets.
        while heap and len(feed) < 10: #O(F)
            __, tweet_id, uid, idx = heapq.heappop(heap) # O(log F)
            feed.append(tweet_id)

            # Add the next older tweet from this user.
            if idx > 0:
                idx -= 1
                time, older_id = self.tweets[uid][idx]

                heapq.heappush(
                    heap, (-time, older_id, uid, idx)
                ) # O(F)

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
