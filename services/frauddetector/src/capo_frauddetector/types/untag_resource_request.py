"""Generated from Smithy shape ``com.amazonaws.frauddetector#UntagResourceRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.fraud_detector_arn
    import capo_frauddetector.types.tag_key_list


class UntagResourceRequest(TypedDict, closed=True):
    resource_arn: "capo_frauddetector.types.fraud_detector_arn.fraudDetectorArn"
    """<p>The ARN of the resource from which to remove the tag.</p>"""
    tag_keys: "capo_frauddetector.types.tag_key_list.tagKeyList"
    """<p>The resource ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UntagResourceRequest) -> dict:
    out: dict = {}
    out["resourceARN"] = value["resource_arn"]
    import capo_frauddetector.types.tag_key_list

    out["tagKeys"] = capo_frauddetector.types.tag_key_list._serialize_aws_json_1_1(
        value["tag_keys"]
    )
    return out
