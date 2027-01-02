"""Generated from Smithy shape ``com.amazonaws.redshiftdata#ListTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_data.types.string
    import capo_redshift_data.types.table_list


class ListTablesResponse(TypedDict, closed=True):
    tables: NotRequired["capo_redshift_data.types.table_list.TableList"]
    """<p>The tables that match the request pattern. </p>"""
    next_token: NotRequired["capo_redshift_data.types.string.String"]
    """<p>A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTablesResponse:
    out: ListTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tables") is not None:
        import capo_redshift_data.types.table_list

        out["tables"] = capo_redshift_data.types.table_list._deserialize_aws_json_1_1(
            data["Tables"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
