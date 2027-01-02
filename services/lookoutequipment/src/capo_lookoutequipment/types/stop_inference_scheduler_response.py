"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#StopInferenceSchedulerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.inference_scheduler_arn
    import capo_lookoutequipment.types.inference_scheduler_name
    import capo_lookoutequipment.types.inference_scheduler_status
    import capo_lookoutequipment.types.model_arn
    import capo_lookoutequipment.types.model_name


class StopInferenceSchedulerResponse(TypedDict, closed=True):
    model_arn: NotRequired["capo_lookoutequipment.types.model_arn.ModelArn"]
    """<p>The Amazon Resource Name (ARN) of the machine learning model used by the inference scheduler being stopped. </p>"""
    model_name: NotRequired["capo_lookoutequipment.types.model_name.ModelName"]
    """<p>The name of the machine learning model used by the inference scheduler being stopped. </p>"""
    inference_scheduler_name: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_name.InferenceSchedulerName"
    ]
    """<p>The name of the inference scheduler being stopped. </p>"""
    inference_scheduler_arn: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_arn.InferenceSchedulerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the inference schedule being stopped. </p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.inference_scheduler_status.InferenceSchedulerStatus"
    ]
    """<p>Indicates the status of the inference scheduler. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StopInferenceSchedulerResponse:
    out: StopInferenceSchedulerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("InferenceSchedulerName") is not None:
        out["inference_scheduler_name"] = data["InferenceSchedulerName"]
    if data.get("InferenceSchedulerArn") is not None:
        out["inference_scheduler_arn"] = data["InferenceSchedulerArn"]
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.inference_scheduler_status

        out["status"] = (
            capo_lookoutequipment.types.inference_scheduler_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
