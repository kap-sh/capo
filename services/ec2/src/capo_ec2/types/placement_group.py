"""Generated from Smithy shape ``com.amazonaws.ec2#PlacementGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.operator_response
    import capo_ec2.types.placement_group_id
    import capo_ec2.types.placement_group_state
    import capo_ec2.types.placement_strategy
    import capo_ec2.types.spread_level
    import capo_ec2.types.string
    import capo_ec2.types.tag_list


class PlacementGroup(TypedDict, closed=True):
    group_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the placement group.</p>"""
    state: NotRequired["capo_ec2.types.placement_group_state.PlacementGroupState"]
    """<p>The state of the placement group.</p>"""
    strategy: NotRequired["capo_ec2.types.placement_strategy.PlacementStrategy"]
    """<p>The placement strategy.</p>"""
    partition_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of partitions. Valid only if <b>strategy</b> is set to <code>partition</code>.</p>"""
    group_id: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the placement group.</p>"""
    tags: NotRequired["capo_ec2.types.tag_list.TagList"]
    """<p>Any tags applied to the placement group.</p>"""
    group_arn: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the placement group.</p>"""
    spread_level: NotRequired["capo_ec2.types.spread_level.SpreadLevel"]
    """<p>The spread level for the placement group. <i>Only</i> Outpost placement groups can be spread across hosts.</p>"""
    linked_group_id: NotRequired["capo_ec2.types.placement_group_id.PlacementGroupId"]
    """<p>Reserved for future use.</p>"""
    operator: NotRequired["capo_ec2.types.operator_response.OperatorResponse"]
    """<p>The service provider that manages the Placement Group.</p>"""
    parent_group_id: NotRequired["capo_ec2.types.placement_group_id.PlacementGroupId"]
    """<p>The ID of the parent placement group.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PlacementGroup:
    out: PlacementGroup = {}  # type: ignore[typeddict-item]
    child_group_name = el.find("groupName")
    if child_group_name is not None:
        out["group_name"] = str(child_group_name.text or "")
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.placement_group_state

        out["state"] = capo_ec2.types.placement_group_state._deserialize_ec2_query(
            child_state
        )
    child_strategy = el.find("strategy")
    if child_strategy is not None:
        import capo_ec2.types.placement_strategy

        out["strategy"] = capo_ec2.types.placement_strategy._deserialize_ec2_query(
            child_strategy
        )
    child_partition_count = el.find("partitionCount")
    if child_partition_count is not None:
        out["partition_count"] = int(child_partition_count.text or "")
    child_group_id = el.find("groupId")
    if child_group_id is not None:
        out["group_id"] = str(child_group_id.text or "")
    child_tags = el.find("tagSet")
    if child_tags is not None:
        import capo_ec2.types.tag_list

        out["tags"] = capo_ec2.types.tag_list._deserialize_ec2_query(child_tags)
    child_group_arn = el.find("groupArn")
    if child_group_arn is not None:
        out["group_arn"] = str(child_group_arn.text or "")
    child_spread_level = el.find("spreadLevel")
    if child_spread_level is not None:
        import capo_ec2.types.spread_level

        out["spread_level"] = capo_ec2.types.spread_level._deserialize_ec2_query(
            child_spread_level
        )
    child_linked_group_id = el.find("linkedGroupId")
    if child_linked_group_id is not None:
        out["linked_group_id"] = str(child_linked_group_id.text or "")
    child_operator = el.find("operator")
    if child_operator is not None:
        import capo_ec2.types.operator_response

        out["operator"] = capo_ec2.types.operator_response._deserialize_ec2_query(
            child_operator
        )
    child_parent_group_id = el.find("parentGroupId")
    if child_parent_group_id is not None:
        out["parent_group_id"] = str(child_parent_group_id.text or "")
    return out
