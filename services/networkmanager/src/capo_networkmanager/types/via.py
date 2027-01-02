"""Generated from Smithy shape ``com.amazonaws.networkmanager#Via``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.network_function_group_list
    import capo_networkmanager.types.with_edge_overrides_list


class Via(TypedDict, closed=True):
    network_function_groups: NotRequired[
        "capo_networkmanager.types.network_function_group_list.NetworkFunctionGroupList"
    ]
    """<p>The list of network function groups associated with the service insertion action.</p>"""
    with_edge_overrides: NotRequired[
        "capo_networkmanager.types.with_edge_overrides_list.WithEdgeOverridesList"
    ]
    """<p>Describes any edge overrides. An edge override is a specific edge to be used for traffic.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Via:
    out: Via = {}  # type: ignore[typeddict-item]
    if data.get("NetworkFunctionGroups") is not None:
        import capo_networkmanager.types.network_function_group_list

        out["network_function_groups"] = (
            capo_networkmanager.types.network_function_group_list._deserialize_json(
                data["NetworkFunctionGroups"]
            )
        )
    if data.get("WithEdgeOverrides") is not None:
        import capo_networkmanager.types.with_edge_overrides_list

        out["with_edge_overrides"] = (
            capo_networkmanager.types.with_edge_overrides_list._deserialize_json(
                data["WithEdgeOverrides"]
            )
        )
    return out
