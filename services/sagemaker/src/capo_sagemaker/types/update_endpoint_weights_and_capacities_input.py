"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateEndpointWeightsAndCapacitiesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.desired_weight_and_capacity_list
    import capo_sagemaker.types.endpoint_name


class UpdateEndpointWeightsAndCapacitiesInput(TypedDict, closed=True):
    endpoint_name: NotRequired["capo_sagemaker.types.endpoint_name.EndpointName"]
    """<p>The name of an existing SageMaker endpoint.</p>"""
    desired_weights_and_capacities: NotRequired[
        "capo_sagemaker.types.desired_weight_and_capacity_list.DesiredWeightAndCapacityList"
    ]
    """<p>An object that provides new capacity and weight values for a variant.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateEndpointWeightsAndCapacitiesInput) -> dict:
    out: dict = {}
    if "endpoint_name" in value:
        out["EndpointName"] = value["endpoint_name"]
    if "desired_weights_and_capacities" in value:
        import capo_sagemaker.types.desired_weight_and_capacity_list

        out["DesiredWeightsAndCapacities"] = (
            capo_sagemaker.types.desired_weight_and_capacity_list._serialize_aws_json_1_1(
                value["desired_weights_and_capacities"]
            )
        )
    return out
