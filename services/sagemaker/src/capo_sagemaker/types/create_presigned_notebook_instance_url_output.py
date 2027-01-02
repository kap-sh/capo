"""Generated from Smithy shape ``com.amazonaws.sagemaker#CreatePresignedNotebookInstanceUrlOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.notebook_instance_url


class CreatePresignedNotebookInstanceUrlOutput(TypedDict, closed=True):
    authorized_url: NotRequired[
        "capo_sagemaker.types.notebook_instance_url.NotebookInstanceUrl"
    ]
    """<p>A JSON object that contains the URL string. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreatePresignedNotebookInstanceUrlOutput:
    out: CreatePresignedNotebookInstanceUrlOutput = {}  # type: ignore[typeddict-item]
    if data.get("AuthorizedUrl") is not None:
        out["authorized_url"] = data["AuthorizedUrl"]
    return out
