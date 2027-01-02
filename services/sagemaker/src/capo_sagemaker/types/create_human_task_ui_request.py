"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateHumanTaskUiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_task_ui_name
    import capo_sagemaker.types.tag_list
    import capo_sagemaker.types.ui_template


class CreateHumanTaskUiRequest(TypedDict, closed=True):
    human_task_ui_name: NotRequired[
        "capo_sagemaker.types.human_task_ui_name.HumanTaskUiName"
    ]
    """<p>The name of the user interface you are creating.</p>"""
    ui_template: NotRequired["capo_sagemaker.types.ui_template.UiTemplate"]
    tags: NotRequired["capo_sagemaker.types.tag_list.TagList"]
    """<p>An array of key-value pairs that contain metadata to help you categorize and organize a human review workflow user interface. Each tag consists of a key and a value, both of which you define.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateHumanTaskUiRequest) -> dict:
    out: dict = {}
    if "human_task_ui_name" in value:
        out["HumanTaskUiName"] = value["human_task_ui_name"]
    if "ui_template" in value:
        import capo_sagemaker.types.ui_template

        out["UiTemplate"] = capo_sagemaker.types.ui_template._serialize_aws_json_1_1(
            value["ui_template"]
        )
    if "tags" in value:
        import capo_sagemaker.types.tag_list

        out["Tags"] = capo_sagemaker.types.tag_list._serialize_aws_json_1_1(
            value["tags"]
        )
    return out
