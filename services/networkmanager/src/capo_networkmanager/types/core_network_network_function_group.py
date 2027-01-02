"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkNetworkFunctionGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string
    import capo_networkmanager.types.external_region_code_list
    import capo_networkmanager.types.service_insertion_segments


class CoreNetworkNetworkFunctionGroup(TypedDict, closed=True):
    name: NotRequired["capo_networkmanager.types.constrained_string.ConstrainedString"]
    """<p>The name of the network function group.</p>"""
    edge_locations: NotRequired[
        "capo_networkmanager.types.external_region_code_list.ExternalRegionCodeList"
    ]
    """<p>The core network edge locations.</p>"""
    segments: NotRequired[
        "capo_networkmanager.types.service_insertion_segments.ServiceInsertionSegments"
    ]
    """<p>The segments associated with the network function group.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoreNetworkNetworkFunctionGroup:
    out: CoreNetworkNetworkFunctionGroup = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("EdgeLocations") is not None:
        import capo_networkmanager.types.external_region_code_list

        out["edge_locations"] = (
            capo_networkmanager.types.external_region_code_list._deserialize_json(
                data["EdgeLocations"]
            )
        )
    if data.get("Segments") is not None:
        import capo_networkmanager.types.service_insertion_segments

        out["segments"] = (
            capo_networkmanager.types.service_insertion_segments._deserialize_json(
                data["Segments"]
            )
        )
    return out
