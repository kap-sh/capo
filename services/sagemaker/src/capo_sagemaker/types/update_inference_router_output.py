"""Generated from Smithy shape ``com.amazonaws.sagemaker#UpdateInferenceRouterOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.inference_router_arn


class UpdateInferenceRouterOutput(TypedDict, closed=True):
    inference_router_arn: NotRequired[
        "capo_sagemaker.types.inference_router_arn.InferenceRouterArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the inference router.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateInferenceRouterOutput:
    out: UpdateInferenceRouterOutput = {}  # type: ignore[typeddict-item]
    if data.get("InferenceRouterArn") is not None:
        out["inference_router_arn"] = data["InferenceRouterArn"]
    return out
