"""Generated from Smithy shape ``com.amazonaws.sagemaker#DeleteHumanTaskUiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_task_ui_name


class DeleteHumanTaskUiRequest(TypedDict, closed=True):
    human_task_ui_name: NotRequired[
        "capo_sagemaker.types.human_task_ui_name.HumanTaskUiName"
    ]
    """<p>The name of the human task user interface (work task template) you want to delete.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeleteHumanTaskUiRequest) -> dict:
    out: dict = {}
    if "human_task_ui_name" in value:
        out["HumanTaskUiName"] = value["human_task_ui_name"]
    return out
