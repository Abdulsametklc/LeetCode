class Solution(object):
    def maxWidthOfVerticalArea(self, points):
        u = 0
        points.sort(key=lambda x: x[0])
        for i in range(len(points) - 1):
            if points[i+1][0] - points[i][0] > u:
                u = points[i+1][0] - points[i][0]
        
        return u
