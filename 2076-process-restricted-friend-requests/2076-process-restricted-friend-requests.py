class UnionFind:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x: int, y: int) -> None:
        root_x = self.find(x)
        root_y = self.find(y)
        if root_x != root_y:
            if self.rank[root_x] < self.rank[root_y]:
                self.parent[root_x] = root_y
            elif self.rank[root_x] > self.rank[root_y]:
                self.parent[root_y] = root_x
            else:
                self.parent[root_y] = root_x
                self.rank[root_x] += 1


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        uf = UnionFind(n)
        result = []

        for u, v in requests:
            root_u = uf.find(u)
            root_v = uf.find(v)

            # Already in the same friend group
            if root_u == root_v:
                result.append(True)
                continue

            can_connect = True
            for x, y in restrictions:
                root_x = uf.find(x)
                root_y = uf.find(y)

                # Check if merging root_u and root_v connects restricted pair (x, y)
                if (root_x == root_u and root_y == root_v) or (
                    root_x == root_v and root_y == root_u
                ):
                    can_connect = False
                    break

            if can_connect:
                uf.union(root_u, root_v)
                result.append(True)
            else:
                result.append(False)

        return result
