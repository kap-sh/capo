"""Generated from Smithy shape ``com.amazonaws.frauddetector#UpdateVariableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.string


class UpdateVariableRequest(TypedDict, closed=True):
    name: "capo_frauddetector.types.string.string"
    """<p>The name of the variable.</p>"""
    default_value: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The new default value of the variable.</p>"""
    description: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The new description.</p>"""
    variable_type: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The variable type. For more information see <a href="https://docs.aws.amazon.com/frauddetector/latest/ug/create-a-variable.html#variable-types">Variable types</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateVariableRequest) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    if "default_value" in value:
        out["defaultValue"] = value["default_value"]
    if "description" in value:
        out["description"] = value["description"]
    if "variable_type" in value:
        out["variableType"] = value["variable_type"]
    return out
