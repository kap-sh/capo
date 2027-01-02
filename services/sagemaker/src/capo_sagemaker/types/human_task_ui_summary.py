"""Generated from Smithy shape ``com.amazonaws.sagemaker#HumanTaskUiSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_task_ui_arn
    import capo_sagemaker.types.human_task_ui_name
    import capo_sagemaker.types.timestamp


class HumanTaskUiSummary(TypedDict, closed=True):
    human_task_ui_name: NotRequired[
        "capo_sagemaker.types.human_task_ui_name.HumanTaskUiName"
    ]
    """<p>The name of the human task user interface.</p>"""
    human_task_ui_arn: NotRequired[
        "capo_sagemaker.types.human_task_ui_arn.HumanTaskUiArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the human task user interface.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A timestamp when SageMaker created the human task user interface.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> HumanTaskUiSummary:
    out: HumanTaskUiSummary = {}  # type: ignore[typeddict-item]
    if data.get("HumanTaskUiName") is not None:
        out["human_task_ui_name"] = data["HumanTaskUiName"]
    if data.get("HumanTaskUiArn") is not None:
        out["human_task_ui_arn"] = data["HumanTaskUiArn"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    return out
