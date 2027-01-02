"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.amazon_resource_name
    import capo_timestream_write.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_timestream_write.types.amazon_resource_name.AmazonResourceName"
    """<p> Identifies the Timestream resource to which tags should be added. This value is an Amazon Resource Name (ARN). </p>"""
    tags: "capo_timestream_write.types.tag_list.TagList"
    """<p> The tags to be assigned to the Timestream resource. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    import capo_timestream_write.types.tag_list

    out["Tags"] = capo_timestream_write.types.tag_list._serialize_aws_json_1_0(
        value["tags"]
    )
    return out
