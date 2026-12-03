from collections import defaultdict, deque


class Solution:

  def sortItems(
      self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
  ) -> list[int]:
    next_group = m
    for i in range(n):
      if group[i] == -1:
        group[i] = next_group
        next_group += 1

    total_groups = next_group

    item_adj = defaultdict(list)
    item_indeg = [0] * n

    group_adj = defaultdict(set)
    group_indeg = [0] * total_groups

    for curr in range(n):
      curr_g = group[curr]
      for prev in beforeItems[curr]:
        item_adj[prev].append(curr)
        item_indeg[curr] += 1

        prev_g = group[prev]
        if prev_g != curr_g and curr_g not in group_adj[prev_g]:
          group_adj[prev_g].add(curr_g)
          group_indeg[curr_g] += 1

    def topo_sort(adj, indeg, num_nodes):
      q = deque([u for u in range(num_nodes) if indeg[u] == 0])
      order = []
      while q:
        u = q.popleft()
        order.append(u)
        for v in adj[u]:
          indeg[v] -= 1
          if indeg[v] == 0:
            q.append(v)
      return order if len(order) == num_nodes else []

    sorted_items = topo_sort(item_adj, item_indeg, n)
    if not sorted_items:
      return []

    sorted_groups = topo_sort(group_adj, group_indeg, total_groups)
    if not sorted_groups:
      return []

    grouped_items = defaultdict(list)
    for item in sorted_items:
      grouped_items[group[item]].append(item)

    result = []
    for g in sorted_groups:
      result.extend(grouped_items[g])

    return result
