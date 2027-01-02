"""Generated from Smithy shape ``com.amazonaws.ssm#TargetPreview``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.integer
    import capo_ssm.types.string


class TargetPreview(TypedDict, closed=True):
    count: "capo_ssm.types.integer.Integer"
    """<p>The number of resources of a certain type included in an execution preview.</p>"""
    target_type: NotRequired["capo_ssm.types.string.String"]
    """<p>A type of resource that was included in the execution preview.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TargetPreview:
    out: TargetPreview = {}  # type: ignore[typeddict-item]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("TargetType") is not None:
        out["target_type"] = data["TargetType"]
    return out
