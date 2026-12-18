"""Generated from Smithy shape ``com.amazonaws.rbin#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_rbin.types.rule_arn
    import capo_rbin.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_rbin.types.rule_arn.RuleArn"
    """<p>The Amazon Resource Name (ARN) of the retention rule.</p>"""
    tag_keys: "capo_rbin.types.tag_key_list.TagKeyList"
    """<p>The tag keys of the tags to unassign. All tags that have the specified tag key are unassigned.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UntagResourceRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> UntagResourceRequest:
    out: UntagResourceRequest = {}  # type: ignore[typeddict-item]
    if data.get("ResourceArn") is not None:
        out["resource_arn"] = data["ResourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("TagKeys") is not None:
        import capo_rbin.types.tag_key_list

        out["tag_keys"] = capo_rbin.types.tag_key_list.deserialize_json(data["TagKeys"])
    else:
        out["tag_keys"] = []
    return out
