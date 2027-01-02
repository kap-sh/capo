"""Generated from Smithy shape ``com.amazonaws.bcmdataexports#ListTablesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_data_exports.types.next_page_token
    import capo_bcm_data_exports.types.table_list


class ListTablesResponse(TypedDict, closed=True):
    tables: NotRequired["capo_bcm_data_exports.types.table_list.TableList"]
    """<p>The list of tables.</p>"""
    next_token: NotRequired["capo_bcm_data_exports.types.next_page_token.NextPageToken"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTablesResponse:
    out: ListTablesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Tables") is not None:
        import capo_bcm_data_exports.types.table_list

        out["tables"] = (
            capo_bcm_data_exports.types.table_list._deserialize_aws_json_1_1(
                data["Tables"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
