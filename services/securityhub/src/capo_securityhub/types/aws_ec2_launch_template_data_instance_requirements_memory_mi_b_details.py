"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails(
    TypedDict, closed=True
):
    max: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The maximum amount of memory, in MiB. </p>"""
    min: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The minimum amount of memory, in MiB. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails,
) -> dict:
    out: dict = {}
    if "max" in value:
        out["Max"] = value["max"]
    if "min" in value:
        out["Min"] = value["min"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails:
    out: AwsEc2LaunchTemplateDataInstanceRequirementsMemoryMiBDetails = {}  # type: ignore[typeddict-item]
    if data.get("Max") is not None:
        out["max"] = data["Max"]
    if data.get("Min") is not None:
        out["min"] = data["Min"]
    return out
