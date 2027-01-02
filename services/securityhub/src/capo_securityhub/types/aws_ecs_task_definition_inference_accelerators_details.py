"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionInferenceAcceleratorsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionInferenceAcceleratorsDetails(TypedDict, closed=True):
    device_name: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Elastic Inference accelerator device name.</p>"""
    device_type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The Elastic Inference accelerator type to use.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsTaskDefinitionInferenceAcceleratorsDetails) -> dict:
    out: dict = {}
    if "device_name" in value:
        out["DeviceName"] = value["device_name"]
    if "device_type" in value:
        out["DeviceType"] = value["device_type"]
    return out


def _deserialize_json(data: dict) -> AwsEcsTaskDefinitionInferenceAcceleratorsDetails:
    out: AwsEcsTaskDefinitionInferenceAcceleratorsDetails = {}  # type: ignore[typeddict-item]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("DeviceType") is not None:
        out["device_type"] = data["DeviceType"]
    return out
