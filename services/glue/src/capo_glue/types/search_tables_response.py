"""Generated from Smithy shape ``com.amazonaws.glue#SearchTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table_list
    import capo_glue.types.token


class SearchTablesResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, present if the current list segment is not the last.</p>"""
    table_list: NotRequired["capo_glue.types.table_list.TableList"]
    """<p>A list of the requested <code>Table</code> objects. The <code>SearchTables</code> response returns only the tables that you have access to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> SearchTablesResponse:
    out: SearchTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TableList") is not None:
        import capo_glue.types.table_list

        out["table_list"] = capo_glue.types.table_list._deserialize_aws_json_1_1(
            data["TableList"]
        )
    return out
