"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetwork``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.core_network_arn
    import capo_networkmanager.types.core_network_edge_list
    import capo_networkmanager.types.core_network_id
    import capo_networkmanager.types.core_network_network_function_group_list
    import capo_networkmanager.types.core_network_segment_list
    import capo_networkmanager.types.core_network_state
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.tag_list


class CoreNetwork(TypedDict, closed=True):
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network that your core network is a part of. </p>"""
    core_network_id: NotRequired[
        "capo_networkmanager.types.core_network_id.CoreNetworkId"
    ]
    """<p>The ID of a core network.</p>"""
    core_network_arn: NotRequired[
        "capo_networkmanager.types.core_network_arn.CoreNetworkArn"
    ]
    """<p>The ARN of a core network.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of a core network.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The timestamp when a core network was created.</p>"""
    state: NotRequired["capo_networkmanager.types.core_network_state.CoreNetworkState"]
    """<p>The current state of a core network.</p>"""
    segments: NotRequired[
        "capo_networkmanager.types.core_network_segment_list.CoreNetworkSegmentList"
    ]
    """<p>The segments within a core network.</p>"""
    network_function_groups: NotRequired[
        "capo_networkmanager.types.core_network_network_function_group_list.CoreNetworkNetworkFunctionGroupList"
    ]
    """<p>The network function groups associated with a core network.</p>"""
    edges: NotRequired[
        "capo_networkmanager.types.core_network_edge_list.CoreNetworkEdgeList"
    ]
    """<p>The edges within a core network.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The list of key-value tags associated with a core network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoreNetwork:
    out: CoreNetwork = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("CoreNetworkId") is not None:
        out["core_network_id"] = data["CoreNetworkId"]
    if data.get("CoreNetworkArn") is not None:
        out["core_network_arn"] = data["CoreNetworkArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("State") is not None:
        import capo_networkmanager.types.core_network_state

        out["state"] = capo_networkmanager.types.core_network_state._deserialize_json(
            data["State"]
        )
    if data.get("Segments") is not None:
        import capo_networkmanager.types.core_network_segment_list

        out["segments"] = (
            capo_networkmanager.types.core_network_segment_list._deserialize_json(
                data["Segments"]
            )
        )
    if data.get("NetworkFunctionGroups") is not None:
        import capo_networkmanager.types.core_network_network_function_group_list

        out["network_function_groups"] = (
            capo_networkmanager.types.core_network_network_function_group_list._deserialize_json(
                data["NetworkFunctionGroups"]
            )
        )
    if data.get("Edges") is not None:
        import capo_networkmanager.types.core_network_edge_list

        out["edges"] = (
            capo_networkmanager.types.core_network_edge_list._deserialize_json(
                data["Edges"]
            )
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    return out
