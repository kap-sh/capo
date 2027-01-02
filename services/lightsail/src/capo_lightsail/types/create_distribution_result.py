"""Generated from Smithy shape ``com.amazonaws.lightsail#CreateDistributionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.lightsail_distribution
    import capo_lightsail.types.operation


class CreateDistributionResult(TypedDict, closed=True):
    distribution: NotRequired[
        "capo_lightsail.types.lightsail_distribution.LightsailDistribution"
    ]
    """<p>An object that describes the distribution created.</p>"""
    operation: NotRequired["capo_lightsail.types.operation.Operation"]
    """<p>An array of objects that describe the result of the action, such as the status of the request, the timestamp of the request, and the resources affected by the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateDistributionResult:
    out: CreateDistributionResult = {}  # type: ignore[typeddict-item]
    if data.get("distribution") is not None:
        import capo_lightsail.types.lightsail_distribution

        out["distribution"] = (
            capo_lightsail.types.lightsail_distribution._deserialize_aws_json_1_1(
                data["distribution"]
            )
        )
    if data.get("operation") is not None:
        import capo_lightsail.types.operation

        out["operation"] = capo_lightsail.types.operation._deserialize_aws_json_1_1(
            data["operation"]
        )
    return out
