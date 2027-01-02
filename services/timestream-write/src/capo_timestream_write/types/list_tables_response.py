"""Generated from Smithy shape ``com.amazonaws.timestreamwrite#ListTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_timestream_write.types.string
    import capo_timestream_write.types.table_list


class ListTablesResponse(TypedDict, closed=True):
    tables: NotRequired["capo_timestream_write.types.table_list.TableList"]
    """<p>A list of tables.</p>"""
    next_token: NotRequired["capo_timestream_write.types.string.String"]
    """<p>A token to specify where to start paginating. This is the NextToken from a previously truncated response.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListTablesResponse:
    out: ListTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tables") is not None:
        import capo_timestream_write.types.table_list

        out["tables"] = (
            capo_timestream_write.types.table_list._deserialize_aws_json_1_0(
                data["Tables"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
