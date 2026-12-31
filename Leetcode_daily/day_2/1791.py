class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        edge_count = {}
        for i in range(len(edges)):
            if edges[i][0] not in edge_count:
                edge_count[edges[i][0]]= 0
            if edges[i][1] not in edge_count:
                edge_count[edges[i][1]]= 0
            edge_count[edges[i][0]]+=1
            edge_count[edges[i][1]]+=1
        target = len(edge_count) -1

        for key , value in edge_count.items():
            if value == target:
                return key
        
