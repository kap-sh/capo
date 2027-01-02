"""Generated from Smithy shape ``com.amazonaws.rbin#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.rule_arn
    import capo_rbin.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_rbin.types.rule_arn.RuleArn"
    """<p>The Amazon Resource Name (ARN) of the retention rule.</p>"""
    tags: "capo_rbin.types.tag_list.TagList"
    """<p>Information about the tags to assign to the retention rule.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagResourceRequest) -> dict:
    out: dict = {}
    import capo_rbin.types.tag_list

    out["Tags"] = capo_rbin.types.tag_list._serialize_json(value["tags"])
    return out
