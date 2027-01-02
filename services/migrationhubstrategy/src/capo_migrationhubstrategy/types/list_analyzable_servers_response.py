"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListAnalyzableServersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.analyzable_server_summary_list
    import capo_migrationhubstrategy.types.next_token


class ListAnalyzableServersResponse(TypedDict, closed=True):
    analyzable_servers: NotRequired[
        "capo_migrationhubstrategy.types.analyzable_server_summary_list.AnalyzableServerSummaryList"
    ]
    """The list of analyzable servers with summary information about each server."""
    next_token: NotRequired["capo_migrationhubstrategy.types.next_token.NextToken"]
    """The token you use to retrieve the next set of results, or null if there are no more results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListAnalyzableServersResponse:
    out: ListAnalyzableServersResponse = {}  # type: ignore[typeddict-item]
    if data.get("analyzableServers") is not None:
        import capo_migrationhubstrategy.types.analyzable_server_summary_list

        out["analyzable_servers"] = (
            capo_migrationhubstrategy.types.analyzable_server_summary_list._deserialize_json(
                data["analyzableServers"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
