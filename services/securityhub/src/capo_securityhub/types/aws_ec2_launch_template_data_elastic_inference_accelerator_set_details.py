"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer
    import capo_securityhub.types.non_empty_string


class AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails(
    TypedDict, closed=True
):
    count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p> The number of Elastic Inference accelerators to attach to the instance. </p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The type of Elastic Inference accelerator. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails,
) -> dict:
    out: dict = {}
    if "count" in value:
        out["Count"] = value["count"]
    if "type" in value:
        out["Type"] = value["type"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails:
    out: AwsEc2LaunchTemplateDataElasticInferenceAcceleratorSetDetails = {}  # type: ignore[typeddict-item]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    return out
