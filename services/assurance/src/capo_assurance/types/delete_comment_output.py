"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteCommentOutput``."""

from typing_extensions import TypedDict


class DeleteCommentOutput(TypedDict, closed=True):
    pass


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteCommentOutput) -> dict:
    out: dict = {}
    return out


def deserialize_cbor(data: dict) -> DeleteCommentOutput:
    out: DeleteCommentOutput = {}  # type: ignore[typeddict-item]
    return out
