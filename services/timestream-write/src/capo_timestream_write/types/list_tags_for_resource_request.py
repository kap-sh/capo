"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#ListTagsForResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.amazon_resource_name


class ListTagsForResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_timestream_write.types.amazon_resource_name.AmazonResourceName"
    """<p> The Timestream resource with tags to be listed. This value is an Amazon Resource Name (ARN). </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ListTagsForResourceRequest) -> dict:
    out: dict = {}
    out["ResourceARN"] = value["resource_arn"]
    return out
