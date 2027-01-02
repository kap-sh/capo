"""Generated from Smithy shape ``com.amazonaws.lightsail#GetRelationalDatabaseEventsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.relational_database_event_list
    import capo_lightsail.types.string


class GetRelationalDatabaseEventsResult(TypedDict, closed=True):
    relational_database_events: NotRequired[
        "capo_lightsail.types.relational_database_event_list.RelationalDatabaseEventList"
    ]
    """<p>An object describing the result of your get relational database events request.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetRelationalDatabaseEvents</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetRelationalDatabaseEventsResult:
    out: GetRelationalDatabaseEventsResult = {}  # type: ignore[typeddict-item]
    if data.get("relationalDatabaseEvents") is not None:
        import capo_lightsail.types.relational_database_event_list

        out["relational_database_events"] = (
            capo_lightsail.types.relational_database_event_list._deserialize_aws_json_1_1(
                data["relationalDatabaseEvents"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
