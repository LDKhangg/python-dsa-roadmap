from templates.graph_traversal import bfs, dfs


def test_graph_templates_visit_reachable_nodes() -> None:
    graph = {0: [1, 2], 1: [2], 2: [], 3: []}
    assert bfs(graph, 0) == [0, 1, 2]
    assert dfs(graph, 0) == [0, 1, 2]


def test_graph_templates_handle_cycles_and_missing_start() -> None:
    cyclic_graph = {0: [1], 1: [0]}
    assert bfs(cyclic_graph, 0) == [0, 1]
    assert dfs(cyclic_graph, 0) == [0, 1]

    missing_start_graph = {0: [1], 1: []}
    assert bfs(missing_start_graph, 2) == [2]
    assert dfs(missing_start_graph, 2) == [2]
