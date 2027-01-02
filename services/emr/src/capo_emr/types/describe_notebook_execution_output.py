"""Generated from Smithy shape ``com.amazonaws.emr#DescribeNotebookExecutionOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.notebook_execution


class DescribeNotebookExecutionOutput(TypedDict, closed=True):
    notebook_execution: NotRequired[
        "capo_emr.types.notebook_execution.NotebookExecution"
    ]
    """<p>Properties of the notebook execution.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeNotebookExecutionOutput:
    out: DescribeNotebookExecutionOutput = {}  # type: ignore[typeddict-item]
    if data.get("NotebookExecution") is not None:
        import capo_emr.types.notebook_execution

        out["notebook_execution"] = (
            capo_emr.types.notebook_execution._deserialize_aws_json_1_1(
                data["NotebookExecution"]
            )
        )
    return out
