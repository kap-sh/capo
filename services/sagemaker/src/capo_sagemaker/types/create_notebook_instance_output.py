"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreateNotebookInstanceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.notebook_instance_arn


class CreateNotebookInstanceOutput(TypedDict, closed=True):
    notebook_instance_arn: NotRequired[
        "capo_sagemaker.types.notebook_instance_arn.NotebookInstanceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the notebook instance. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateNotebookInstanceOutput:
    out: CreateNotebookInstanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookInstanceArn") is not None:
        out["notebook_instance_arn"] = data["NotebookInstanceArn"]
    return out
