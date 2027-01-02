"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails(
    TypedDict, closed=True
):
    max: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The maximum amount of memory, in MiB. If this parameter isn't specified, there's no maximum limit. </p>"""
    min: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The minimum amount of memory, in MiB. If <code>0</code> is specified, there's no maximum limit. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails,
) -> dict:
    out: dict = {}
    if "max" in value:
        out["Max"] = value["max"]
    if "min" in value:
        out["Min"] = value["min"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails:
    out: AwsEc2LaunchTemplateDataInstanceRequirementsAcceleratorTotalMemoryMiBDetails = {}  # type: ignore[typeddict-item]
    if data.get("Max") is not None:
        out["max"] = data["Max"]
    if data.get("Min") is not None:
        out["min"] = data["Min"]
    return out
