"""Generated from Smithy shape ``com.amazonaws.sagemaker#CapacitySizeConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.node_unavailability_type
    import capo_sagemaker.types.node_unavailability_value


class CapacitySizeConfig(TypedDict, closed=True):
    type: NotRequired[
        "capo_sagemaker.types.node_unavailability_type.NodeUnavailabilityType"
    ]
    """<p>Specifies whether SageMaker should process the update by amount or percentage of instances.</p>"""
    value: NotRequired[
        "capo_sagemaker.types.node_unavailability_value.NodeUnavailabilityValue"
    ]
    """<p>Specifies the amount or percentage of instances SageMaker updates at a time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CapacitySizeConfig) -> dict:
    out: dict = {}
    if "type" in value:
        import capo_sagemaker.types.node_unavailability_type

        out["Type"] = (
            capo_sagemaker.types.node_unavailability_type._serialize_aws_json_1_1(
                value["type"]
            )
        )
    if "value" in value:
        out["Value"] = value["value"]
    return out


def _deserialize_aws_json_1_1(data: dict) -> CapacitySizeConfig:
    out: CapacitySizeConfig = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        import capo_sagemaker.types.node_unavailability_type

        out["type"] = (
            capo_sagemaker.types.node_unavailability_type._deserialize_aws_json_1_1(
                data["Type"]
            )
        )
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    return out
