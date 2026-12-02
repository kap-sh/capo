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
def serialize_json(value: GetPreparedStatementOutput) -> dict:
    out: dict = {}
    if "prepared_statement" in value:
        import capo_athena.types.prepared_statement

        out["PreparedStatement"] = capo_athena.types.prepared_statement.serialize_json(
            value["prepared_statement"]
        )
    return out


def deserialize_json(data: dict) -> GetPreparedStatementOutput:
    out: GetPreparedStatementOutput = {}  # type: ignore[typeddict-item]
    if data.get("PreparedStatement") is not None:
        import capo_athena.types.prepared_statement

        out["prepared_statement"] = (
            capo_athena.types.prepared_statement.deserialize_json(
                data["PreparedStatement"]
            )
        )
    return out
