"""Generated from Smithy shape ``com.amazonaws.sagemaker#ClusterCapacityRequirements``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.cluster_on_demand_options
    import capo_sagemaker.types.cluster_spot_options


class ClusterCapacityRequirements(TypedDict, closed=True):
    spot: NotRequired["capo_sagemaker.types.cluster_spot_options.ClusterSpotOptions"]
    """<p>Configuration options specific to Spot instances.</p>"""
    on_demand: NotRequired[
        "capo_sagemaker.types.cluster_on_demand_options.ClusterOnDemandOptions"
    ]
    """<p>Configuration options specific to On-Demand instances.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ClusterCapacityRequirements) -> dict:
    out: dict = {}
    if "spot" in value:
        import capo_sagemaker.types.cluster_spot_options

        out["Spot"] = capo_sagemaker.types.cluster_spot_options._serialize_aws_json_1_1(
            value["spot"]
        )
    if "on_demand" in value:
        import capo_sagemaker.types.cluster_on_demand_options

        out["OnDemand"] = (
            capo_sagemaker.types.cluster_on_demand_options._serialize_aws_json_1_1(
                value["on_demand"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> ClusterCapacityRequirements:
    out: ClusterCapacityRequirements = {}  # type: ignore[typeddict-item]
    if data.get("Spot") is not None:
        import capo_sagemaker.types.cluster_spot_options

        out["spot"] = (
            capo_sagemaker.types.cluster_spot_options._deserialize_aws_json_1_1(
                data["Spot"]
            )
        )
    if data.get("OnDemand") is not None:
        import capo_sagemaker.types.cluster_on_demand_options

        out["on_demand"] = (
            capo_sagemaker.types.cluster_on_demand_options._deserialize_aws_json_1_1(
                data["OnDemand"]
            )
        )
    return out
