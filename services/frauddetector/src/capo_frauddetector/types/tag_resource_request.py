"""Generated from Smithy shape ``com.amazonaws.frauddetector#TagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.tag_list


class TagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"
    """<p>The resource ARN.</p>"""
    tags: "capo_frauddetector.types.tag_list.tagList"
    """<p>The tags to assign to the resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TagResourceRequest) -> dict:
    out: dict = {}
    out["resourceARN"] = value["resource_arn"]
    import capo_frauddetector.types.tag_list

    out["tags"] = capo_frauddetector.types.tag_list._serialize_aws_json_1_1(
        value["tags"]
    )
    return out
