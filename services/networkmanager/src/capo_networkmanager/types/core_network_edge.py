"""Generated from Smithy shape ``com.amazonaws.networkmanager#CoreNetworkEdge``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_networkmanager.types.constrained_string_list
    import capo_networkmanager.types.external_region_code
    import capo_networkmanager.types.long


class CoreNetworkEdge(TypedDict, closed=True):
    edge_location: NotRequired[
        "capo_networkmanager.types.external_region_code.ExternalRegionCode"
    ]
    """<p>The Region where a core network edge is located.</p>"""
    asn: NotRequired["capo_networkmanager.types.long.Long"]
    """<p>The ASN of a core network edge.</p>"""
    inside_cidr_blocks: NotRequired[
        "capo_networkmanager.types.constrained_string_list.ConstrainedStringList"
    ]
    """<p>The inside IP addresses used for core network edges.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CoreNetworkEdge:
    out: CoreNetworkEdge = {}  # type: ignore[typeddict-item]
    if data.get("EdgeLocation") is not None:
        out["edge_location"] = data["EdgeLocation"]
    if data.get("Asn") is not None:
        out["asn"] = data["Asn"]
    if data.get("InsideCidrBlocks") is not None:
        import capo_networkmanager.types.constrained_string_list

        out["inside_cidr_blocks"] = (
            capo_networkmanager.types.constrained_string_list._deserialize_json(
                data["InsideCidrBlocks"]
            )
        )
    return out
