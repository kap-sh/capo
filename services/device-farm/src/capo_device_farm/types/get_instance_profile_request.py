"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetInstanceProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name


class GetInstanceProfileRequest(TypedDict, closed=True):
    arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of an instance profile.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetInstanceProfileRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
