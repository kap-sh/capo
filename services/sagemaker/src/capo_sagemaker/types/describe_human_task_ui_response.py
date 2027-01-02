"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeHumanTaskUiResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_task_ui_arn
    import capo_sagemaker.types.human_task_ui_name
    import capo_sagemaker.types.human_task_ui_status
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.ui_template_info


class DescribeHumanTaskUiResponse(TypedDict, closed=True):
    human_task_ui_arn: NotRequired[
        "capo_sagemaker.types.human_task_ui_arn.HumanTaskUiArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the human task user interface (worker task template).</p>"""
    human_task_ui_name: NotRequired[
        "capo_sagemaker.types.human_task_ui_name.HumanTaskUiName"
    ]
    """<p>The name of the human task user interface (worker task template).</p>"""
    human_task_ui_status: NotRequired[
        "capo_sagemaker.types.human_task_ui_status.HumanTaskUiStatus"
    ]
    """<p>The status of the human task user interface (worker task template). Valid values are listed below.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when the human task user interface was created.</p>"""
    ui_template: NotRequired["capo_sagemaker.types.ui_template_info.UiTemplateInfo"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeHumanTaskUiResponse:
    out: DescribeHumanTaskUiResponse = {}  # type: ignore[typeddict-item]
    if data.get("HumanTaskUiArn") is not None:
        out["human_task_ui_arn"] = data["HumanTaskUiArn"]
    if data.get("HumanTaskUiName") is not None:
        out["human_task_ui_name"] = data["HumanTaskUiName"]
    if data.get("HumanTaskUiStatus") is not None:
        import capo_sagemaker.types.human_task_ui_status

        out["human_task_ui_status"] = (
            capo_sagemaker.types.human_task_ui_status._deserialize_aws_json_1_1(
                data["HumanTaskUiStatus"]
            )
        )
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("UiTemplate") is not None:
        import capo_sagemaker.types.ui_template_info

        out["ui_template"] = (
            capo_sagemaker.types.ui_template_info._deserialize_aws_json_1_1(
                data["UiTemplate"]
            )
        )
    return out
