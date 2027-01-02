"""Generated from Smithy shape ``com.amazonaws.assurance#CommentKey``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.comment_id
    import capo_assurance.types.control_id
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version


class CommentKey(TypedDict, closed=True):
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The control identifier. Optional. If omitted, the operation applies to the full framework.</p>"""
    comment_id: "capo_assurance.types.comment_id.CommentId"
    """<p>The unique identifier of the comment.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CommentKey) -> dict:
    out: dict = {}
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    out["commentId"] = value["comment_id"]
    return out


def _deserialize_cbor(data: dict) -> CommentKey:
    out: CommentKey = {}  # type: ignore[typeddict-item]
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("commentId") is not None:
        out["comment_id"] = data["commentId"]
    else:
        out["comment_id"] = ""
    return out
