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
def serialize_json(value: BatchGetPreparedStatementOutput) -> dict:
    out: dict = {}
    if "prepared_statements" in value:
        import capo_athena.types.prepared_statement_details_list

        out["PreparedStatements"] = (
            capo_athena.types.prepared_statement_details_list.serialize_json(
                value["prepared_statements"]
            )
        )
    if "unprocessed_prepared_statement_names" in value:
        import capo_athena.types.unprocessed_prepared_statement_name_list

        out["UnprocessedPreparedStatementNames"] = (
            capo_athena.types.unprocessed_prepared_statement_name_list.serialize_json(
                value["unprocessed_prepared_statement_names"]
            )
        )
    return out


def deserialize_json(data: dict) -> BatchGetPreparedStatementOutput:
    out: BatchGetPreparedStatementOutput = {}  # type: ignore[typeddict-item]
    if data.get("PreparedStatements") is not None:
        import capo_athena.types.prepared_statement_details_list

        out["prepared_statements"] = (
            capo_athena.types.prepared_statement_details_list.deserialize_json(
                data["PreparedStatements"]
            )
        )
    if data.get("UnprocessedPreparedStatementNames") is not None:
        import capo_athena.types.unprocessed_prepared_statement_name_list

        out["unprocessed_prepared_statement_names"] = (
            capo_athena.types.unprocessed_prepared_statement_name_list.deserialize_json(
                data["UnprocessedPreparedStatementNames"]
            )
        )
    return out
