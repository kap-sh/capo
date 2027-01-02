"""Generated from Smithy shape ``com.amazonaws.waf#TagInfoForResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_waf.types.resource_arn
    import capo_waf.types.tag_list


class TagInfoForResource(TypedDict, closed=True):
    resource_arn: NotRequired["capo_waf.types.resource_arn.ResourceArn"]
    """<p></p>"""
    tag_list: NotRequired["capo_waf.types.tag_list.TagList"]
    """<p></p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TagInfoForResource:
    out: TagInfoForResource = {}  # type: ignore[typeddict-item]
    if data.get("ResourceARN") is not None:
        out["resource_arn"] = data["ResourceARN"]
    if data.get("TagList") is not None:
        import capo_waf.types.tag_list

        out["tag_list"] = capo_waf.types.tag_list._deserialize_aws_json_1_1(
            data["TagList"]
        )
    return out
