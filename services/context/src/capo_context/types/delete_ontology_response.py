"""Generated from Smithy shape ``com.amazonaws.context#DeleteOntologyResponse``."""

from typing_extensions import TypedDict


class DeleteOntologyResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOntologyResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteOntologyResponse:
    out: DeleteOntologyResponse = {}  # type: ignore[typeddict-item]
    return out
