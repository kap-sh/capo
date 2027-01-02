"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateEndpointWeightsAndCapacitiesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.endpoint_arn


class UpdateEndpointWeightsAndCapacitiesOutput(TypedDict, closed=True):
    endpoint_arn: NotRequired["capo_sagemaker.types.endpoint_arn.EndpointArn"]
    """<p>The Amazon Resource Name (ARN) of the updated endpoint.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateEndpointWeightsAndCapacitiesOutput:
    out: UpdateEndpointWeightsAndCapacitiesOutput = {}  # type: ignore[typeddict-item]
    if data.get("EndpointArn") is not None:
        out["endpoint_arn"] = data["EndpointArn"]
    return out
