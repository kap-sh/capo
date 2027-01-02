"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails(
    TypedDict, closed=True
):
    max: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The maximum number of vCPUs. </p>"""
    min: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The minimum number of vCPUs. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails,
) -> dict:
    out: dict = {}
    if "max" in value:
        out["Max"] = value["max"]
    if "min" in value:
        out["Min"] = value["min"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails:
    out: AwsEc2LaunchTemplateDataInstanceRequirementsVCpuCountDetails = {}  # type: ignore[typeddict-item]
    if data.get("Max") is not None:
        out["max"] = data["Max"]
    if data.get("Min") is not None:
        out["min"] = data["Min"]
    return out
