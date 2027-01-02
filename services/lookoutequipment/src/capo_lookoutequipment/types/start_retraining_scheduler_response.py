"""Generated from Smithy shape ``com.amazonaws.lookoutequipment#StartRetrainingSchedulerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lookoutequipment.types.model_arn
    import capo_lookoutequipment.types.model_name
    import capo_lookoutequipment.types.retraining_scheduler_status


class StartRetrainingSchedulerResponse(TypedDict, closed=True):
    model_name: NotRequired["capo_lookoutequipment.types.model_name.ModelName"]
    """<p>The name of the model whose retraining scheduler is being started. </p>"""
    model_arn: NotRequired["capo_lookoutequipment.types.model_arn.ModelArn"]
    """<p>The ARN of the model whose retraining scheduler is being started. </p>"""
    status: NotRequired[
        "capo_lookoutequipment.types.retraining_scheduler_status.RetrainingSchedulerStatus"
    ]
    """<p>The status of the retraining scheduler. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> StartRetrainingSchedulerResponse:
    out: StartRetrainingSchedulerResponse = {}  # type: ignore[typeddict-item]
    if data.get("ModelName") is not None:
        out["model_name"] = data["ModelName"]
    if data.get("ModelArn") is not None:
        out["model_arn"] = data["ModelArn"]
    if data.get("Status") is not None:
        import capo_lookoutequipment.types.retraining_scheduler_status

        out["status"] = (
            capo_lookoutequipment.types.retraining_scheduler_status._deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    return out
