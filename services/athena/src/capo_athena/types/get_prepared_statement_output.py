"""Generated from Smithy shape ``com.amazonaws.athena#GetPreparedStatementOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.prepared_statement


class GetPreparedStatementOutput(TypedDict, closed=True):
    prepared_statement: NotRequired[
        "capo_athena.types.prepared_statement.PreparedStatement"
    ]
    """<p>The name of the prepared statement that was retrieved.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetPreparedStatementOutput:
    out: GetPreparedStatementOutput = {}  # type: ignore[typeddict-item]
    if data.get("PreparedStatement") is not None:
        import capo_athena.types.prepared_statement

        out["prepared_statement"] = (
            capo_athena.types.prepared_statement._deserialize_json(
                data["PreparedStatement"]
            )
        )
    return out
