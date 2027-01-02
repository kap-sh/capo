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
def _deserialize_cbor(data: dict) -> GetCommentOutput:
    out: GetCommentOutput = {}  # type: ignore[typeddict-item]
    if data.get("comment") is not None:
        import capo_assurance.types.comment

        out["comment"] = capo_assurance.types.comment._deserialize_cbor(data["comment"])
    else:
        raise DeserializationError("GetCommentOutput.comment required")
    return out


def _redact_sensitive(value: GetCommentOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comment" in value:
        import capo_assurance.types.comment

        out["comment"] = capo_assurance.types.comment._redact_sensitive(
            value["comment"]
        )
    return out
