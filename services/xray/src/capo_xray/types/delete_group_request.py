"""Generated from Smithy shape ``com.amazonaws.xray#DeleteGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_xray.types.group_arn
    import capo_xray.types.group_name


class DeleteGroupRequest(TypedDict, closed=True):
    group_name: NotRequired["capo_xray.types.group_name.GroupName"]
    """<p>The case-sensitive name of the group.</p>"""
    group_arn: NotRequired["capo_xray.types.group_arn.GroupARN"]
    """<p>The ARN of the group that was generated on creation.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteGroupRequest) -> dict:
    out: dict = {}
    if "group_name" in value:
        out["GroupName"] = value["group_name"]
    if "group_arn" in value:
        out["GroupARN"] = value["group_arn"]
    return out
