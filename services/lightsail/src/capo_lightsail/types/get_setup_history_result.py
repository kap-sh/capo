"""Generated from Smithy shape ``com.amazonaws.lightsail#GetSetupHistoryResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.setup_history_list
    import capo_lightsail.types.setup_history_page_token


class GetSetupHistoryResult(TypedDict, closed=True):
    setup_history: NotRequired[
        "capo_lightsail.types.setup_history_list.setupHistoryList"
    ]
    """<p>The historical information that's returned.</p>"""
    next_page_token: NotRequired[
        "capo_lightsail.types.setup_history_page_token.SetupHistoryPageToken"
    ]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetSetupHistory</code> request and specify the next page token using the pageToken parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetSetupHistoryResult:
    out: GetSetupHistoryResult = {}  # type: ignore[typeddict-item]
    if data.get("setupHistory") is not None:
        import capo_lightsail.types.setup_history_list

        out["setup_history"] = (
            capo_lightsail.types.setup_history_list._deserialize_aws_json_1_1(
                data["setupHistory"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
