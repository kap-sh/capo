"""Generated from Smithy shape ``com.amazonaws.redshiftdata#DescribeTableResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_data.types.column_list
    import capo_redshift_data.types.string


class DescribeTableResponse(TypedDict, closed=True):
    table_name: NotRequired["capo_redshift_data.types.string.String"]
    """<p>The table name. </p>"""
    column_list: NotRequired["capo_redshift_data.types.column_list.ColumnList"]
    """<p>A list of columns in the table. </p>"""
    next_token: NotRequired["capo_redshift_data.types.string.String"]
    """<p>A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeTableResponse:
    out: DescribeTableResponse = {}  # type: ignore[typeddict-item]
    if data.get("TableName") is not None:
        out["table_name"] = data["TableName"]
    if data.get("ColumnList") is not None:
        import capo_redshift_data.types.column_list

        out["column_list"] = (
            capo_redshift_data.types.column_list._deserialize_aws_json_1_1(
                data["ColumnList"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
