"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListCollectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.collectors
    import capo_migrationhubstrategy.types.next_token


class ListCollectorsResponse(TypedDict, closed=True):
    collectors: NotRequired["capo_migrationhubstrategy.types.collectors.Collectors"]
    """<p> The list of all the installed collectors. </p>"""
    next_token: NotRequired["capo_migrationhubstrategy.types.next_token.NextToken"]
    """<p> The token you use to retrieve the next set of results, or null if there are no more results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListCollectorsResponse:
    out: ListCollectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Collectors") is not None:
        import capo_migrationhubstrategy.types.collectors

        out["collectors"] = (
            capo_migrationhubstrategy.types.collectors._deserialize_json(
                data["Collectors"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
