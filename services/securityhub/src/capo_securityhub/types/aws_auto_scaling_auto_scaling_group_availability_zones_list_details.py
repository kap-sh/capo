"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails(
    TypedDict, closed=True
):
    value: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the Availability Zone.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails,
) -> dict:
    out: dict = {}
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails:
    out: AwsAutoScalingAutoScalingGroupAvailabilityZonesListDetails = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
