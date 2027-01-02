"""Generated from Smithy shape ``com.amazonaws.glue#CreateScriptResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.python_script
    import capo_glue.types.scala_code


class CreateScriptResponse(TypedDict, closed=True):
    python_script: NotRequired["capo_glue.types.python_script.PythonScript"]
    """<p>The Python script generated from the DAG.</p>"""
    scala_code: NotRequired["capo_glue.types.scala_code.ScalaCode"]
    """<p>The Scala code generated from the DAG.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateScriptResponse:
    out: CreateScriptResponse = {}  # type: ignore[typeddict-item]
    if data.get("PythonScript") is not None:
        out["python_script"] = data["PythonScript"]
    if data.get("ScalaCode") is not None:
        out["scala_code"] = data["ScalaCode"]
    return out
