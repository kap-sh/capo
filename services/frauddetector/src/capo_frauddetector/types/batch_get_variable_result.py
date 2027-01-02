"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchGetVariableResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.batch_get_variable_error_list
    import capo_frauddetector.types.variable_list


class BatchGetVariableResult(TypedDict, closed=True):
    variables: NotRequired["capo_frauddetector.types.variable_list.VariableList"]
    """<p>The returned variables.</p>"""
    errors: NotRequired[
        "capo_frauddetector.types.batch_get_variable_error_list.BatchGetVariableErrorList"
    ]
    """<p>The errors from the request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetVariableResult:
    out: BatchGetVariableResult = {}  # type: ignore[typeddict-item]
    if data.get("variables") is not None:
        import capo_frauddetector.types.variable_list

        out["variables"] = (
            capo_frauddetector.types.variable_list._deserialize_aws_json_1_1(
                data["variables"]
            )
        )
    if data.get("errors") is not None:
        import capo_frauddetector.types.batch_get_variable_error_list

        out["errors"] = (
            capo_frauddetector.types.batch_get_variable_error_list._deserialize_aws_json_1_1(
                data["errors"]
            )
        )
    return out
