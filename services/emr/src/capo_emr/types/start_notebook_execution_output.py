"""Generated from Smithy shape ``com.amazonaws.emr#StartNotebookExecutionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.xml_string_max_len256


class StartNotebookExecutionOutput(TypedDict, closed=True):
    notebook_execution_id: NotRequired[
        "capo_emr.types.xml_string_max_len256.XmlStringMaxLen256"
    ]
    """<p>The unique identifier of the notebook execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartNotebookExecutionOutput:
    out: StartNotebookExecutionOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookExecutionId") is not None:
        out["notebook_execution_id"] = data["NotebookExecutionId"]
    return out
