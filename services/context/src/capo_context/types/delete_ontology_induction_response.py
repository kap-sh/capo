"""Generated from Smithy shape ``com.amazonaws.context#DeleteOntologyInductionResponse``."""

from typing_extensions import TypedDict


class DeleteOntologyInductionResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteOntologyInductionResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteOntologyInductionResponse:
    out: DeleteOntologyInductionResponse = {}  # type: ignore[typeddict-item]
    return out
