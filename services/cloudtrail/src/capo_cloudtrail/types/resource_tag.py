"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ResourceTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.string
    import capo_cloudtrail.types.tags_list


class ResourceTag(TypedDict, closed=True):
    resource_id: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>Specifies the ARN of the resource.</p>"""
    tags_list: NotRequired["capo_cloudtrail.types.tags_list.TagsList"]
    """<p>A list of tags.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceTag:
    out: ResourceTag = {}  # type: ignore[typeddict-item]
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("TagsList") is not None:
        import capo_cloudtrail.types.tags_list

        out["tags_list"] = capo_cloudtrail.types.tags_list._deserialize_aws_json_1_1(
            data["TagsList"]
        )
    return out
