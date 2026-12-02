"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteEvidenceOutput``."""

from typing_extensions import TypedDict


class DeleteEvidenceOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteEvidenceOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteEvidenceOutput:
    out: DeleteEvidenceOutput = {}  # type: ignore[typeddict-item]
    return out
