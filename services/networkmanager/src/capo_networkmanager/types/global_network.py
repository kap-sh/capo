"""Generated from Smithy shape ``com.amazonaws.networkmanager#GlobalNetwork``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.date_time
    import capo_networkmanager.types.global_network_arn
    import capo_networkmanager.types.global_network_id
    import capo_networkmanager.types.global_network_state
    import capo_networkmanager.types.tag_list


class GlobalNetwork(TypedDict, closed=True):
    global_network_id: NotRequired[
        "capo_networkmanager.types.global_network_id.GlobalNetworkId"
    ]
    """<p>The ID of the global network.</p>"""
    global_network_arn: NotRequired[
        "capo_networkmanager.types.global_network_arn.GlobalNetworkArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the global network.</p>"""
    description: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The description of the global network.</p>"""
    created_at: NotRequired["capo_networkmanager.types.date_time.DateTime"]
    """<p>The date and time that the global network was created.</p>"""
    state: NotRequired[
        "capo_networkmanager.types.global_network_state.GlobalNetworkState"
    ]
    """<p>The state of the global network.</p>"""
    tags: NotRequired["capo_networkmanager.types.tag_list.TagList"]
    """<p>The tags for the global network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GlobalNetwork:
    out: GlobalNetwork = {}  # type: ignore[typeddict-item]
    if data.get("GlobalNetworkId") is not None:
        out["global_network_id"] = data["GlobalNetworkId"]
    if data.get("GlobalNetworkArn") is not None:
        out["global_network_arn"] = data["GlobalNetworkArn"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("CreatedAt") is not None:
        import capo_networkmanager.types.date_time

        out["created_at"] = capo_networkmanager.types.date_time._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("State") is not None:
        import capo_networkmanager.types.global_network_state

        out["state"] = capo_networkmanager.types.global_network_state._deserialize_json(
            data["State"]
        )
    if data.get("Tags") is not None:
        import capo_networkmanager.types.tag_list

        out["tags"] = capo_networkmanager.types.tag_list._deserialize_json(data["Tags"])
    return out
