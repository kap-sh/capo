"""Generated from Smithy shape ``com.amazonaws.assurance#UntagResourceOutput``."""

from typing_extensions import TypedDict


class UntagResourceOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UntagResourceOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UntagResourceOutput:
    out: UntagResourceOutput = {}  # type: ignore[typeddict-item]
    return out
