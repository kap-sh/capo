"""Generated from Smithy shape ``com.amazonaws.glue#StatementOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.integer_value
    import capo_glue.types.orchestration_string_list
    import capo_glue.types.statement_output_data
    import capo_glue.types.statement_state


class StatementOutput(TypedDict, closed=True):
    data: NotRequired["capo_glue.types.statement_output_data.StatementOutputData"]
    """<p>The code execution output.</p>"""
    execution_count: "capo_glue.types.integer_value.IntegerValue"
    """<p>The execution count of the output.</p>"""
    status: NotRequired["capo_glue.types.statement_state.StatementState"]
    """<p>The status of the code execution output.</p>"""
    error_name: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The name of the error in the output.</p>"""
    error_value: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>The error value of the output.</p>"""
    traceback: NotRequired[
        "capo_glue.types.orchestration_string_list.OrchestrationStringList"
    ]
    """<p>The traceback of the output.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StatementOutput:
    out: StatementOutput = {}  # type: ignore[typeddict-item]
    if data.get("Data") is not None:
        import capo_glue.types.statement_output_data

        out["data"] = capo_glue.types.statement_output_data._deserialize_aws_json_1_1(
            data["Data"]
        )
    if data.get("ExecutionCount") is not None:
        out["execution_count"] = data["ExecutionCount"]
    else:
        out["execution_count"] = 0
    if data.get("Status") is not None:
        import capo_glue.types.statement_state

        out["status"] = capo_glue.types.statement_state._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("ErrorName") is not None:
        out["error_name"] = data["ErrorName"]
    if data.get("ErrorValue") is not None:
        out["error_value"] = data["ErrorValue"]
    if data.get("Traceback") is not None:
        import capo_glue.types.orchestration_string_list

        out["traceback"] = (
            capo_glue.types.orchestration_string_list._deserialize_aws_json_1_1(
                data["Traceback"]
            )
        )
    return out
