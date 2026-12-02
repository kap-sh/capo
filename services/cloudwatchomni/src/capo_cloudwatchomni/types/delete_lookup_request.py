"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DeleteLookupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.lookup_identifier


class DeleteLookupRequest(TypedDict, closed=True):
    identifier: "capo_cloudwatchomni.types.lookup_identifier.LookupIdentifier"
    """The id of the lookup table to delete."""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteLookupRequest) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    return out


def deserialize_cbor(data: dict) -> DeleteLookupRequest:
    out: DeleteLookupRequest = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    return out
