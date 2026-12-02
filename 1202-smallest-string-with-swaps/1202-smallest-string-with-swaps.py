from typing import List
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import connected_components

class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        n = len(s)
        if not pairs or n <= 1:
            return s

        # 1. Construct symmetric sparse CSR adjacency matrix A
        edges = np.asarray(pairs, dtype=np.int32)
        rows = np.concatenate([edges[:, 0], edges[:, 1]])
        cols = np.concatenate([edges[:, 1], edges[:, 0]])
        data = np.ones(rows.shape[0], dtype=np.int8)
        A = csr_matrix((data, (rows, cols)), shape=(n, n))

        # 2. Extract communicating classes (eigenspace basis of lambda = 1)
        num_components, comp = connected_components(A, directed=False)

        # 3. Bilinear contraction H = S @ E^T in R^{k x 26}
        chars = np.frombuffer(s.encode("ascii"), dtype=np.uint8) - 97
        H = np.zeros((num_components, 26), dtype=np.int32)
        np.add.at(H, (comp, chars), 1)

        # 4. Monotonic greedy scatter
        ptr = np.zeros(num_components, dtype=np.int32)
        out = bytearray(n)
        for i in range(n):
            c = comp[i]
            p = ptr[c]
            while H[c, p] == 0:
                p += 1
            H[c, p] -= 1
            ptr[c] = p
            out[i] = p + 97

        return out.decode("ascii") 