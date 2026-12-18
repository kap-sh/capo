"""Generated from Smithy shape ``com.amazonaws.athena#GetPreparedStatementInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_athena.types.statement_name
    import capo_athena.types.work_group_name


class GetPreparedStatementInput(TypedDict, closed=True):
    statement_name: "capo_athena.types.statement_name.StatementName"
    """<p>The name of the prepared statement to retrieve.</p>"""
    work_group: "capo_athena.types.work_group_name.WorkGroupName"
    """<p>The workgroup to which the statement to be retrieved belongs.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetPreparedStatementInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetPreparedStatementInput:
    out: GetPreparedStatementInput = {}  # type: ignore[typeddict-item]
    if data.get("StatementName") is not None:
        out["statement_name"] = data["StatementName"]
    else:
        out["statement_name"] = ""
    if data.get("WorkGroup") is not None:
        out["work_group"] = data["WorkGroup"]
    else:
        out["work_group"] = ""
    return out
