"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeHumanTaskUiRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.human_task_ui_name


class DescribeHumanTaskUiRequest(TypedDict, closed=True):
    human_task_ui_name: NotRequired[
        "capo_sagemaker.types.human_task_ui_name.HumanTaskUiName"
    ]
    """<p>The name of the human task user interface (worker task template) you want information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeHumanTaskUiRequest) -> dict:
    out: dict = {}
    if "human_task_ui_name" in value:
        out["HumanTaskUiName"] = value["human_task_ui_name"]
    return out
