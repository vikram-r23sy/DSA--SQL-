class Solution:
    def diagonalSum(self, mat: list[list[int]]) -> int:
        n=len(mat)
        prim=0
        sec=0
        for i in range(n):
            prim+=mat[i][i]
            sec+=mat[i][n-1-i]
        if n % 2 != 0:
            mid=n//2
            tot=prim+sec-mat[mid][mid]
        else:
            tot=prim+sec
        return tot