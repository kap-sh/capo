"""Generated from Smithy shape ``com.amazonaws.glue#GetTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.table_list
    import capo_glue.types.token


class GetTablesResponse(TypedDict, closed=True):
    table_list: NotRequired["capo_glue.types.table_list.TableList"]
    """<p>A list of the requested <code>Table</code> objects.</p>"""
    next_token: NotRequired["capo_glue.types.token.Token"]
    """<p>A continuation token, present if the current list segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTablesResponse:
    out: GetTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("TableList") is not None:
        import capo_glue.types.table_list

        out["table_list"] = capo_glue.types.table_list._deserialize_aws_json_1_1(
            data["TableList"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
