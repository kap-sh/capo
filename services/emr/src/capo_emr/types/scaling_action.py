"""Generated from Smithy shape ``com.amazonaws.emr#ScalingAction``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.market_type
    import capo_emr.types.simple_scaling_policy_configuration


class ScalingAction(TypedDict, closed=True):
    market: NotRequired["capo_emr.types.market_type.MarketType"]
    """<p>Not available for instance groups. Instance groups use the market type specified for the group.</p>"""
    simple_scaling_policy_configuration: NotRequired[
        "capo_emr.types.simple_scaling_policy_configuration.SimpleScalingPolicyConfiguration"
    ]
    """<p>The type of adjustment the automatic scaling activity makes when triggered, and the periodicity of the adjustment.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ScalingAction) -> dict:
    out: dict = {}
    if "market" in value:
        import capo_emr.types.market_type

        out["Market"] = capo_emr.types.market_type._serialize_aws_json_1_1(
            value["market"]
        )
    if "simple_scaling_policy_configuration" in value:
        import capo_emr.types.simple_scaling_policy_configuration

        out["SimpleScalingPolicyConfiguration"] = (
            capo_emr.types.simple_scaling_policy_configuration._serialize_aws_json_1_1(
                value["simple_scaling_policy_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ScalingAction:
    out: ScalingAction = {}  # type: ignore[typeddict-item]
    if data.get("Market") is not None:
        import capo_emr.types.market_type

        out["market"] = capo_emr.types.market_type._deserialize_aws_json_1_1(
            data["Market"]
        )
    if data.get("SimpleScalingPolicyConfiguration") is not None:
        import capo_emr.types.simple_scaling_policy_configuration

        out["simple_scaling_policy_configuration"] = (
            capo_emr.types.simple_scaling_policy_configuration._deserialize_aws_json_1_1(
                data["SimpleScalingPolicyConfiguration"]
            )
        )
    return out
