"""Generated from Smithy shape ``com.amazonaws.context#DeleteAgentContextResponse``."""

from typing_extensions import TypedDict


class DeleteAgentContextResponse(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteAgentContextResponse) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteAgentContextResponse:
    out: DeleteAgentContextResponse = {}  # type: ignore[typeddict-item]
    return out
