"""Generated from Smithy shape ``com.amazonaws.glue#GetDataflowGraphRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.python_script


class GetDataflowGraphRequest(TypedDict, closed=True):
    python_script: NotRequired["capo_glue.types.python_script.PythonScript"]
    """<p>The Python script to transform.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetDataflowGraphRequest) -> dict:
    out: dict = {}
    if "python_script" in value:
        out["PythonScript"] = value["python_script"]
    return out
