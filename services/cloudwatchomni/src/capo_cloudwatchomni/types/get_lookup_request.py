"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetLookupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.lookup_identifier


class GetLookupRequest(TypedDict, closed=True):
    identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier"
    """The id of the lookup table to return."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetLookupRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out
