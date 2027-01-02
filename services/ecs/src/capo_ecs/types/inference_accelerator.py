"""Generated from Smithy shape ``com.amazonaws.ecs#InferenceAccelerator``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class InferenceAccelerator(TypedDict, closed=True):
    device_name: "capo_ecs.types.string.String"
    """<p>The Elastic Inference accelerator device name. The <code>deviceName</code> must also be referenced in a container definition as a <a href="https://docs.aws.amazon.com/AmazonECS/latest/APIReference/API_ResourceRequirement.html">ResourceRequirement</a>.</p>"""
    device_type: "capo_ecs.types.string.String"
    """<p>The Elastic Inference accelerator type to use.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: InferenceAccelerator) -> dict:
    out: dict = {}
    out["deviceName"] = value["device_name"]
    out["deviceType"] = value["device_type"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> InferenceAccelerator:
    out: InferenceAccelerator = {}  # type: ignore[typeddict-item]
    if data.get("deviceName") is not None:
        out["device_name"] = data["deviceName"]
    else:
        out["device_name"] = ""
    if data.get("deviceType") is not None:
        out["device_type"] = data["deviceType"]
    else:
        out["device_type"] = ""
    return out
