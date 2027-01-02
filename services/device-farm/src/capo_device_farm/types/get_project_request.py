"""Generated from Smithy shape ``com.amazonaws.devicefarm#GetProjectRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.amazon_resource_name


class GetProjectRequest(TypedDict, closed=True):
    arn: "capo_device_farm.types.amazon_resource_name.AmazonResourceName"
    """<p>The project's ARN.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetProjectRequest) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out
