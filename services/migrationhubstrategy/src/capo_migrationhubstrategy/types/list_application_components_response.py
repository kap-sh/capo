"""Generated from Smithy shape ``com.amazonaws.migrationhubstrategy#ListApplicationComponentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhubstrategy.types.application_component_details
    import capo_migrationhubstrategy.types.next_token


class ListApplicationComponentsResponse(TypedDict, closed=True):
    application_component_infos: NotRequired[
        "capo_migrationhubstrategy.types.application_component_details.ApplicationComponentDetails"
    ]
    """<p> The list of application components with detailed information about each component. </p>"""
    next_token: NotRequired["capo_migrationhubstrategy.types.next_token.NextToken"]
    """<p> The token you use to retrieve the next set of results, or null if there are no more results. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationComponentsResponse:
    out: ListApplicationComponentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("applicationComponentInfos") is not None:
        import capo_migrationhubstrategy.types.application_component_details

        out["application_component_infos"] = (
            capo_migrationhubstrategy.types.application_component_details._deserialize_json(
                data["applicationComponentInfos"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
