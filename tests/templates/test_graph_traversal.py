from templates.graph_traversal import bfs, dfs


def test_graph_templates_visit_reachable_nodes() -> None:
    graph = {0: [1, 2], 1: [2], 2: [], 3: []}
    assert bfs(graph, 0) == [0, 1, 2]
    assert dfs(graph, 0) == [0, 1, 2]
