from collections import defaultdict 
from datetime import datetime

'''
    Idea: 
    Building methods which facilitate behaviors on twitter

    Constraints:
    A user can have multiple followers 
    A user can post multiple tweets 
    Read heavy system - getNewsFeed called often?
    All ids are ints
    TweetIds are unqiue 
    Assume User will not follow themselves  
    a user should not follow another user twice 
    Assume every user will be assigned a distinct userId

    Requirements:
    postTweet -> append tweet to a user's list of tweets
    follow -> append followee to a follower's list of followees 
    unfollow -> remove followee from a follower's list of followees 
    getNewsFeed -> source from a user's own list of tweets and the list of tweets of their followees and return the top 10 most recent 

    Associate a tweetId with a time 
'''

class Twitter:

    def __init__(self):
        #map a user to a list of tweets (time of creation, tweetId) they created
        self.tweets = defaultdict(list)

        #map follower -> list of followees 
        self.followees = defaultdict(set)

        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1 

        self.tweets[userId].append((self.time, tweetId))
    '''
        Sorting TC:
        n is the number of userId tweets
        F is the number of users the user follows
        m is the max number of tweets per user the user follows

        iterating through user tweets = n 
        iterating through all user's followings' tweets = F * m
        sorting all n + F * m collected tweets = (n + (F * m))log(n + (F * m))
        other ops are O(1)

        n + F * m + (n + (F * m))log(n + (F * m))
    '''

    def getNewsFeed(self, userId: int) -> List[int]:
        #will contain a list of all tweets for a user -> tweets of their own, tweets from users they follow
        all_tweets = []

        #populate all tweets 
        for tweet in self.tweets[userId]:
            all_tweets.append(tweet)
        
        for followee in self.followees[userId]:
            for tweet in self.tweets[followee]:
                all_tweets.append(tweet)

        #sort by time in desc since we want more recent ones aka greater times - sorted by tuple[0] aka time 
        all_tweets.sort(reverse=True)

        most_recent = []
        
        #obtain 10 most recent 
        for i in range(10):
            if i < len(all_tweets): 
                most_recent.append(all_tweets[i])
            else:
                break

        #sort 10 most recent by time - most recent
        most_recent.sort(reverse=True)

        #get times 
        res = []

        for _, id in most_recent:
            res.append(id)

        return res 


    def follow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId:
            self.followees[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId != followerId and followeeId in self.followees[followerId]:
            self.followees[followerId].remove(followeeId)
