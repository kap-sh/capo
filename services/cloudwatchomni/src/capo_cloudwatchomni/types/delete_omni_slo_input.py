"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteOmniSloInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_id
    import capo_cloudwatchomni.types.space_id


class DeleteOmniSloInput(TypedDict, closed=True):
    space_id: "capo_cloudwatchomni.types.space_id.SpaceId"
    """The unique ID of the space that owns the SLO."""
    slo_id: "capo_cloudwatchomni.types.slo_id.SloId"
    """The SLO to delete."""
    force: NotRequired["bool"]
    """Delete the SLO even when alerts reference it. Those alerts go to their noData state. Defaults to false."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteOmniSloInput) -> dict:
    out: dict = {}
    out["spaceId"] = value["space_id"]
    out["sloId"] = value["slo_id"]
    if "force" in value:
        out["force"] = value["force"]
    return out
