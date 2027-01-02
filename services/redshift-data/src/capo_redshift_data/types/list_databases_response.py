"""Generated from Smithy shape ``com.amazonaws.redshiftdata#ListDatabasesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_data.types.database_list
    import capo_redshift_data.types.string


class ListDatabasesResponse(TypedDict, closed=True):
    databases: NotRequired["capo_redshift_data.types.database_list.DatabaseList"]
    """<p>The names of databases. </p>"""
    next_token: NotRequired["capo_redshift_data.types.string.String"]
    """<p>A value that indicates the starting point for the next set of response records in a subsequent request. If a value is returned in a response, you can retrieve the next set of records by providing this returned NextToken value in the next NextToken parameter and retrying the command. If the NextToken field is empty, all response records have been retrieved for the request. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListDatabasesResponse:
    out: ListDatabasesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Databases") is not None:
        import capo_redshift_data.types.database_list

        out["databases"] = (
            capo_redshift_data.types.database_list._deserialize_aws_json_1_1(
                data["Databases"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
