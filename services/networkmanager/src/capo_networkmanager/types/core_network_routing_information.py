"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkRoutingInformation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.constrained_string_list
    import capo_networkmanager.types.routing_information_next_hop


class CoreNetworkRoutingInformation(TypedDict, closed=True):
    prefix: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The IP prefix for the route.</p>"""
    next_hop: NotRequired[
        "capo_networkmanager.types.routing_information_next_hop.RoutingInformationNextHop"
    ]
    """<p>The next hop information for the route.</p>"""
    local_preference: NotRequired[
        "capo_networkmanager.types.constrained_string.ConstrainedString"
    ]
    """<p>The BGP local preference value for the route.</p>"""
    med: NotRequired["capo_networkmanager.types.constrained_string.ConstrainedString"]
    """<p>The BGP Multi-Exit Discriminator (MED) value for the route.</p>"""
    as_path: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The BGP AS path for the route.</p>"""
    communities: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The BGP community values for the route.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoreNetworkRoutingInformation:
    out: CoreNetworkRoutingInformation = {}  # type: ignore[typeddict-item]
    if data.get("Prefix") is not None:
        out["prefix"] = data["Prefix"]
    if data.get("NextHop") is not None:
        import capo_networkmanager.types.routing_information_next_hop

        out["next_hop"] = (
            capo_networkmanager.types.routing_information_next_hop._deserialize_json(
                data["NextHop"]
            )
        )
    if data.get("LocalPreference") is not None:
        out["local_preference"] = data["LocalPreference"]
    if data.get("Med") is not None:
        out["med"] = data["Med"]
    if data.get("AsPath") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["as_path"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["AsPath"]
            )
        )
    if data.get("Communities") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["communities"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["Communities"]
            )
        )
    return out
