"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetOmniSloInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.space_id


class GetOmniSloInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space that owns the SLO."""
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The identifier of the SLO to retrieve."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetOmniSloInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["sloId"] = value["slo_id"]
    return out


def deserialize_cbor(data: dict) -> GetOmniSloInput:
    out: GetOmniSloInput = {}  # type: ignore[typeddict-item]
    if data.get("spaceId") is not None:
        out["space_id"] = data["spaceId"]
    else:
        out["space_id"] = ""
    if data.get("sloId") is not None:
        out["slo_id"] = data["sloId"]
    else:
        out["slo_id"] = ""
    return out
