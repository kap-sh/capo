"""Generated from Smithy shape ``com.amazonaws.assurance#GetCommentOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_assurance.errors import DeserializationError

if TYPE_CHECKING:
    import capo_assurance.types.comment


class GetCommentOutput(TypedDict, closed=True):
    comment: "capo_assurance.types.comment.Comment"
    """<p>The comment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetCommentOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.comment

    out["comment"] = capo_assurance.types.comment.serialize_cbor(value["comment"])
    return out


def deserialize_cbor(data: dict) -> GetCommentOutput:
    out: GetCommentOutput = {}  # type: ignore[typeddict-item]
    if data.get("comment") is not None:
        import capo_assurance.types.comment

        out["comment"] = capo_assurance.types.comment.deserialize_cbor(data["comment"])
    else:
        raise DeserializationError("GetCommentOutput.comment required")
    return out


def redact_sensitive(value: GetCommentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comment" in value:
        import capo_assurance.types.comment

        out["comment"] = capo_assurance.types.comment.redact_sensitive(value["comment"])
    return out
