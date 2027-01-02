"""Generated from Smithy shape ``com.amazonaws.devicefarm#DeleteUploadRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name


class DeleteUploadRequest(TypedDict, closed=True):
    arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    """<p>Represents the Amazon Resource Name (ARN) of the Device Farm upload to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteUploadRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
