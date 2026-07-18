from templates.nodes import ListNode, TreeNode


def test_node_templates_store_links() -> None:
    list_tail = ListNode(2)
    assert ListNode(1, list_tail).next is list_tail
    tree_left = TreeNode(1)
    assert TreeNode(2, tree_left, None).left is tree_left
