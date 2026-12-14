# CMPS 6610 Problem Set 05
## Answers

**Name:** Kailee Segarra

## 1. Shortest shortest paths

**1b)** Work and span

I modified Dijkstra's algorithm so that the priority queue stores pairs (total weight, number of edges). If two paths have the same weight, the pair with fewer edges is smaller. Adding an edge increases the pair by (edge weight, 1), so the usual Dijkstra argument still applies.

There are at most $O(|E|)$ heap insertions and deletions, each taking $O(\log(|E|+1))$ work. Initializing the distances takes $O(|V|)$ work. Therefore the work is $O(|V|+|E|\log(|E|+1))$. The implementation is sequential, so the span has the same bound.

## 2. Expression Trees

**2a)** Expression tree algorithm with work and span

Scan the parenthesized expression from left to right using a stack for operators and a stack for tree nodes. For each literal, push a leaf node. When a parenthesized binary operation is complete, pop its operator and two operand trees, create an operator node with those trees as children (in their original order), and push the resulting tree. The final tree on the stack is $T_E$. Each token is processed a constant number of times. Work: $O(n)$. Span: $O(n)$ for this sequential construction.

**2b)** Corresponding arithmetic expression work and span?

Evaluate the left and right subtrees in parallel and apply the operator to their results. Every node is evaluated once, so the work is $O(n)$ and the span is $O(h)$, where $h$ is the height of the tree (counting levels). This is $O(\log n)$ span for a balanced tree and $O(n)$ in the worst case.

**2c)** Work/span to update a previously computed value

If the previous values are stored at each node, change the leaf and recompute only its ancestors up to the root. With a pointer to the leaf and parent links, the work and span are both $O(h)$: $O(\log n)$ for a balanced tree or $O(n)$ in the worst case. If the variable occurs at multiple leaves, update all those leaves and their affected ancestors; work is proportional to the number of affected nodes, and span is $O(h)$ if independent branches are updated in parallel.

## 3. Improving Dijkstra

**3a)** Maximum depth of a $d$-ary heap

For a heap containing $n$ elements, each level has up to $d$ times as many nodes as the preceding level. The maximum depth is $O(\log_d n)$ (for $d\ge 2$).

**3b)** Work done by `delete-min` and `insert` operations in a $d$-ary heap.

- `delete-min`: $O(d\log_d n)$ because we compare up to $d$ children at each level while moving down.
- `insert`: $O(\log_d n)$ because we compare with only one parent at each level while moving up.

**3c)** New bound on the work for Dijkstra's using $d$-ary heap

Using a heap with one entry per unsettled vertex, there are at most $|V|$ delete-min operations and $O(|E|)$ priority updates (insertions or decrease-key operations). A decrease-key operation moves upward just like insertion. The heap size is at most $|V|$.

$$W=O(|V|d\log_d |V|+|E|\log_d |V|+|V|+|E|).$$

For a connected graph this simplifies to $O((|V|d+|E|)\log_d |V|)$ (with $2\le d\le |V|$). This assumes an indexed heap supporting decrease-key rather than the lazy duplicate-entry heap used in 1a.

**3d)** What value of $d$ yields an overall running time of $O(|E|)$?

Choose $d=\lceil |E|/|V|\rceil=\lceil |V|^\epsilon\rceil$ (at least 2). Then $|V|d=O(|E|)$ and $\log_d |V|\le 1/\epsilon$.

$$W=O(|E|/\epsilon)=O(|E|)$$

assuming $\epsilon$ is a fixed positive constant.

## 4. All-pairs shortest paths using Dynamic Programming

**4a)** Compute $\mathit{APSP}(i,j,k)$ for all $i,j,k$.

![Given graph](apsp_example.jpg)

Rows represent $i$ and columns represent $j$, in order 0, 1, 2. Starting with direct edge weights and zero on the diagonal, the initial matrix is:

| $k=-1$ | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 0 | -2 | 2 |
| 1 | -2 | 0 | 1 |
| 2 | 2 | 1 | 0 |

Applying the recurrence in 4c to the preceding matrix at each step gives:

| $k=0$ | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | 0 | -2 | 2 |
| 1 | -2 | -4 | 0 |
| 2 | 2 | 0 | 0 |

| $k=1$ | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | -4 | -6 | -2 |
| 1 | -6 | -8 | -4 |
| 2 | -2 | -4 | 0 |

| $k=2$ | 0 | 1 | 2 |
|---|---:|---:|---:|
| 0 | -4 | -6 | -2 |
| 1 | -6 | -8 | -4 |
| 2 | -2 | -4 | 0 |

The graph is undirected and has a negative edge (0,1). Traversing that edge back and forth creates a negative-weight closed walk. Therefore the matrices above are the formal DP results, not finite unrestricted shortest-walk distances. In the full graph all shortest-walk costs are unbounded below. If paths are required to be simple (no repeated vertices), the distance matrices instead are:

| $k$ | Row 0 | Row 1 | Row 2 |
|---|---|---|---|
| 0 | (0, -2, 2) | (-2, 0, 0) | (2, 0, 0) |
| 1 | (0, -2, -1) | (-2, 0, 0) | (-1, 0, 0) |
| 2 | (0, -2, -1) | (-2, 0, 0) | (-1, 0, 0) |

**4b)** Relationship between $\mathit{APSP}(i,j,1)$ and $\mathit{APSP}(i,j,2)$

The path either uses vertex 2 as an intermediate vertex or does not. We can calculate the next value using only the previous layer:

$$\mathit{APSP}(i,j,2)=\min(\mathit{APSP}(i,j,1),\mathit{APSP}(i,2,1)+\mathit{APSP}(2,j,1)).$$

**4c)** Optimal substructure property

$$\mathit{APSP}(i,j,k)=\min(\mathit{APSP}(i,j,k-1),\mathit{APSP}(i,k,k-1)+\mathit{APSP}(k,j,k-1)).$$

The first option excludes vertex $k$ as an intermediate vertex. The second option goes through $k$ and combines two smaller subproblems. The base case $k=-1$ uses direct edge weights, zero for $i=j$, and infinity for missing edges. The recurrence gives shortest-path distances when there are no negative cycles.

**4d)** Number of distinct subproblems and resulting work

There are $n$ choices each for $i$, $j$, and $k$, plus the base layer. Thus there are $\Theta(n^3)$ distinct subproblems. Each subproblem takes constant work after its dependencies have been computed. Total work is $\Theta(n^3)$.

**4e)** Compare the work against running Dijkstra $n$ times.

Running binary-heap Dijkstra $n$ times takes $O(n|E|\log |E|)$ work for a connected graph with nonnegative weights. For a dense graph with $|E|=\Theta(n^2)$, this bound is $O(n^3\log n)$, compared to $\Theta(n^3)$ for the DP algorithm. For a sparse graph with $|E|=\Theta(n)$, repeated Dijkstra takes $O(n^2\log n)$, which is better. So the DP algorithm is not always better. It also supports negative edges as long as there are no negative cycles, unlike Dijkstra.

## 5. Spanning trees

**5a)** Is a solution to MST guaranteed to be a solution to MMET? Why or why not?

Yes. Let $e$ be a maximum-weight edge in an MST $T$. Removing $e$ divides $T$ into two components. Suppose another spanning tree had all edge weights strictly smaller than the weight of $e$. It must have an edge crossing between these two components, and that edge would be lighter than $e$. Replacing $e$ with this edge gives a spanning tree of smaller total weight, contradicting the fact that $T$ is an MST. Therefore every MST is also an MMET.

**5b)** Algorithm to find the next best spanning tree

1. Find an MST $T$ using Kruskal's algorithm.
2. For each edge $e$ in $T$, temporarily remove $e$ from the original graph and run Kruskal again.
3. If the resulting graph is connected, save the new spanning tree and its total weight.
4. Restore the removed edge and repeat. Return the lowest-weight tree among the saved trees, or report that no alternative exists.

Every different spanning tree excludes at least one edge of $T$, so this considers the best alternative for every possible missing MST edge. If multiple MSTs exist, the next distinct tree may have the same total weight.

**5c)** Work of the algorithm

Kruskal's algorithm takes $O(|E|\log |E|)$ work. An MST contains $|V|-1$ edges, so we run Kruskal once initially and at most $|V|-1$ more times. The total work is $O(|V||E|\log |E|)$.
