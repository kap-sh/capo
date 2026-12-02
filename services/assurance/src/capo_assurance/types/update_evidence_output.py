"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateEvidenceOutput``."""

from typing_extensions import TypedDict


class UpdateEvidenceOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateEvidenceOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdateEvidenceOutput:
    out: UpdateEvidenceOutput = {}  # type: ignore[typeddict-item]
    return out
