"""Generated from Smithy shape ``com.amazonaws.glue#GetPlanResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.python_script
    import capo_glue.types.scala_code


class GetPlanResponse(TypedDict, closed=True):
    python_script: NotRequired["capo_glue.types.python_script.PythonScript"]
    """<p>A Python script to perform the mapping.</p>"""
    scala_code: NotRequired["capo_glue.types.scala_code.ScalaCode"]
    """<p>The Scala code to perform the mapping.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetPlanResponse:
    out: GetPlanResponse = {}  # type: ignore[typeddict-item]
    if data.get("PythonScript") is not None:
        out["python_script"] = data["PythonScript"]
    if data.get("ScalaCode") is not None:
        out["scala_code"] = data["ScalaCode"]
    return out
