"""Generated from Smithy shape ``com.amazonaws.mgn#ListNetworkMigrationCodeGenerationSegmentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mgn.types.network_migration_code_generation_segments_list
    import capo_mgn.types.pagination_token


class ListNetworkMigrationCodeGenerationSegmentsResponse(TypedDict, closed=True):
    items: NotRequired[
        "capo_mgn.types.network_migration_code_generation_segments_list.NetworkMigrationCodeGenerationSegmentsList"
    ]
    """<p>A list of network migration code generation segments.</p>"""
    next_token: NotRequired["capo_mgn.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListNetworkMigrationCodeGenerationSegmentsResponse:
    out: ListNetworkMigrationCodeGenerationSegmentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_mgn.types.network_migration_code_generation_segments_list

        out["items"] = (
            capo_mgn.types.network_migration_code_generation_segments_list._deserialize_json(
                data["items"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
