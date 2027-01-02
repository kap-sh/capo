"""Generated from Smithy shape ``com.amazonaws.kendra#CreateQuerySuggestionsBlockListResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.query_suggestions_block_list_id


class CreateQuerySuggestionsBlockListResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_kendra.types.query_suggestions_block_list_id.QuerySuggestionsBlockListId"
    ]
    """<p>The identifier of the block list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateQuerySuggestionsBlockListResponse:
    out: CreateQuerySuggestionsBlockListResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
