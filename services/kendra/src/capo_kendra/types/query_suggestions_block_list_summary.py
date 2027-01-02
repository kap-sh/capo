"""Generated from Smithy shape ``com.amazonaws.kendra#QuerySuggestionsBlockListSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.integer
    import capo_kendra.types.query_suggestions_block_list_id
    import capo_kendra.types.query_suggestions_block_list_name
    import capo_kendra.types.query_suggestions_block_list_status
    import capo_kendra.types.timestamp


class QuerySuggestionsBlockListSummary(TypedDict, closed=True):
    id: NotRequired[
        "capo_kendra.types.query_suggestions_block_list_id.QuerySuggestionsBlockListId"
    ]
    """<p>The identifier of a block list.</p>"""
    name: NotRequired[
        "capo_kendra.types.query_suggestions_block_list_name.QuerySuggestionsBlockListName"
    ]
    """<p>The name of the block list.</p>"""
    status: NotRequired[
        "capo_kendra.types.query_suggestions_block_list_status.QuerySuggestionsBlockListStatus"
    ]
    """<p>The status of the block list.</p>"""
    created_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the block list was created.</p>"""
    updated_at: NotRequired["capo_kendra.types.timestamp.Timestamp"]
    """<p>The Unix timestamp when the block list was last updated.</p>"""
    item_count: NotRequired["capo_kendra.types.integer.Integer"]
    """<p>The number of items in the block list file.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> QuerySuggestionsBlockListSummary:
    out: QuerySuggestionsBlockListSummary = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Status") is not None:
        import capo_kendra.types.query_suggestions_block_list_status

        out["status"] = (
            capo_kendra.types.query_suggestions_block_list_status._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_kendra.types.timestamp

        out["created_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["CreatedAt"]
        )
    if data.get("UpdatedAt") is not None:
        import capo_kendra.types.timestamp

        out["updated_at"] = capo_kendra.types.timestamp._deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("ItemCount") is not None:
        out["item_count"] = data["ItemCount"]
    return out
