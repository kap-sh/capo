"""Generated from Smithy shape ``com.amazonaws.lightsail#GetActiveNamesResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.string
    import capo_lightsail.types.string_list


class GetActiveNamesResult(TypedDict, closed=True):
    active_names: NotRequired["capo_lightsail.types.string_list.StringList"]
    """<p>The list of active names returned by the get active names request.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetActiveNames</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetActiveNamesResult:
    out: GetActiveNamesResult = {}  # type: ignore[typeddict-item]
    if data.get("activeNames") is not None:
        import capo_lightsail.types.string_list

        out["active_names"] = (
            capo_lightsail.types.string_list._deserialize_aws_json_1_1(
                data["activeNames"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
