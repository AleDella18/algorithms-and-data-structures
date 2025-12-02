import heapq
from collections import defaultdict
import copy


class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.followers = defaultdict(list)
        self.time = 0
    
    def postTweet(self, userId,TweetId):
        self.tweets[userId].append((self.time,TweetId))
        # increment the time (in realty is decrement to keep the property of the maxheap)
        self.time -=1
    
    def getNewsFeed(self,userId):
        # create a deepcopy of the value of the dict
        maxheap = copy.deepcopy(self.tweets[userId])

        # search between its followers
        for followers in self.followers[userId]:
            maxheap.extend(copy.deepcopy(self.tweets[followers]))
        
        heapq.heapify(maxheap)
        res = []
        l = min(10,len(maxheap))

        for i in range(l):
            res.append(heapq.heappop(maxheap)[1])
        
        return res
    
    def follow(self, followerId, followeeId):
        # checks that followeeId hasn.t already followed followerId
        if followeeId not in self.followers[followerId]:
            self.followers[followerId].append(followeeId)
    
    def unfollow(self, followerId, followeeId):
        # avoid remove value error
        if followeeId in self.followers[followeeId]:
            self.followers[followerId].remove(followeeId)
    

# test 1
twitter = Twitter()
twitter.postTweet(1, 10); # User 1 posts a new tweet with id = 10.
twitter.postTweet(2, 20); # User 2 posts a new tweet with id = 20.
twitter.getNewsFeed(1);   # User 1's news feed should only contain their own tweets -> [10].
twitter.getNewsFeed(2);   # User 2's news feed should only contain their own tweets -> [20].
twitter.follow(1, 2);   # User 1 follows user 2.
twitter.getNewsFeed(1);   # User 1's news feed should contain both tweets from user 1 and user 2 -> [20, 10].
twitter.getNewsFeed(2);   # User 2's news feed should still only contain their own tweets -> [20].
twitter.unfollow(1, 2);   # User 1 follows user 2.
twitter.getNewsFeed(1);   # User 1's news feed should only contain their own tweets -> [10].





