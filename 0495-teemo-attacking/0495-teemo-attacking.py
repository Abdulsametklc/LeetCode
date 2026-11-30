class Solution(object):
    def findPoisonedDuration(self, timeSeries, duration):
        count = 0
        for i in range(len(timeSeries)-1):
            if timeSeries[i+1] - timeSeries[i] > duration:
                count += duration
            else:
                count += timeSeries[i+1] - timeSeries[i]
            
        return count + duration