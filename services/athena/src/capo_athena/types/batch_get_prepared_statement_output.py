"""Generated from Smithy shape ``com.amazonaws.athena#BatchGetPreparedStatementOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.prepared_statement_details_list
    import capo_athena.types.unprocessed_prepared_statement_name_list


class BatchGetPreparedStatementOutput(TypedDict, closed=True):
    prepared_statements: NotRequired[
        "capo_athena.types.prepared_statement_details_list.PreparedStatementDetailsList"
    ]
    """<p>The list of prepared statements returned.</p>"""
    unprocessed_prepared_statement_names: NotRequired[
        "capo_athena.types.unprocessed_prepared_statement_name_list.UnprocessedPreparedStatementNameList"
    ]
    """<p>A list of one or more prepared statements that were requested but could not be returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchGetPreparedStatementOutput:
    out: BatchGetPreparedStatementOutput = {}  # type: ignore[typeddict-item]
    if data.get("PreparedStatements") is not None:
        import capo_athena.types.prepared_statement_details_list

        out["prepared_statements"] = (
            capo_athena.types.prepared_statement_details_list._deserialize_json(
                data["PreparedStatements"]
            )
        )
    if data.get("UnprocessedPreparedStatementNames") is not None:
        import capo_athena.types.unprocessed_prepared_statement_name_list

        out["unprocessed_prepared_statement_names"] = (
            capo_athena.types.unprocessed_prepared_statement_name_list._deserialize_json(
                data["UnprocessedPreparedStatementNames"]
            )
        )
    return out
