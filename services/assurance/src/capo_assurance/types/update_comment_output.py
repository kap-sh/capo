"""Generated from Smithy shape ``com.amazonaws.assurance#UpdateCommentOutput``."""

from typing_extensions import TypedDict


class UpdateCommentOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: UpdateCommentOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> UpdateCommentOutput:
    out: UpdateCommentOutput = {}  # type: ignore[typeddict-item]
    return out
