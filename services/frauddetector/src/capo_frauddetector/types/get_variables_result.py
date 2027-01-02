"""Generated from Smithy shape ``com.amazonaws.frauddetector#GetVariablesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.string
    import capo_frauddetector.types.variable_list


class GetVariablesResult(TypedDict, closed=True):
    variables: NotRequired["capo_frauddetector.types.variable_list.VariableList"]
    """<p>The names of the variables returned. </p>"""
    next_token: NotRequired["capo_frauddetector.types.string.string"]
    """<p>The next page token to be used in subsequent requests. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetVariablesResult:
    out: GetVariablesResult = {}  # type: ignore[typeddict-item]
    if data.get("variables") is not None:
        import capo_frauddetector.types.variable_list

        out["variables"] = (
            capo_frauddetector.types.variable_list._deserialize_aws_json_1_1(
                data["variables"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
