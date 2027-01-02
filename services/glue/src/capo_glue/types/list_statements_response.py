"""Generated from Smithy shape ``com.amazonaws.glue#ListStatementsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.orchestration_token
    import capo_glue.types.statement_list


class ListStatementsResponse(TypedDict, closed=True):
    statements: NotRequired["capo_glue.types.statement_list.StatementList"]
    """<p>Returns the list of statements.</p>"""
    next_token: NotRequired["capo_glue.types.orchestration_token.OrchestrationToken"]
    """<p>A continuation token, if not all statements have yet been returned.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListStatementsResponse:
    out: ListStatementsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Statements") is not None:
        import capo_glue.types.statement_list

        out["statements"] = capo_glue.types.statement_list._deserialize_aws_json_1_1(
            data["Statements"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
