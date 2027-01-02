"""Generated from Smithy shape ``com.amazonaws.networkmanager#RoutingPolicyAssociationDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string_list


class RoutingPolicyAssociationDetail(TypedDict, closed=True):
    routing_policy_names: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The names of the routing policies in the association.</p>"""
    shared_segments: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The names of the segments that are shared with each other in the association.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RoutingPolicyAssociationDetail:
    out: RoutingPolicyAssociationDetail = {}  # type: ignore[typeddict-item]
    if data.get("RoutingPolicyNames") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["routing_policy_names"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["RoutingPolicyNames"]
            )
        )
    if data.get("SharedSegments") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["shared_segments"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["SharedSegments"]
            )
        )
    return out
