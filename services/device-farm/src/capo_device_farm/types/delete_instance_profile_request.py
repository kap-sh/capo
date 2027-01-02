"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeleteInstanceProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name


class DeleteInstanceProfileRequest(TypedDict, closed=True):
    arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    """<p>The Amazon Resource Name (ARN) of the instance profile you are requesting to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteInstanceProfileRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
