"""Generated from Smithy shape ``com.amazonaws.glue#GetStatementResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.statement


class GetStatementResponse(TypedDict, closed=True):
    statement: NotRequired["capo_glue.types.statement.Statement"]
    """<p>Returns the statement.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetStatementResponse:
    out: GetStatementResponse = {}  # type: ignore[typeddict-item]
    if data.get("Statement") is not None:
        import capo_glue.types.statement

        out["statement"] = capo_glue.types.statement._deserialize_aws_json_1_1(
            data["Statement"]
        )
    return out
