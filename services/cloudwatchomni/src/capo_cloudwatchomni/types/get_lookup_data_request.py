"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#GetLookupDataRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.lookup_identifier


class GetLookupDataRequest(TypedDict, closed=True):
    identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier"
    """The id of the lookup table whose content to return."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetLookupDataRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out
