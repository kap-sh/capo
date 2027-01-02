"""Generated from Smithy shape ``com.amazonaws.lightsail#GetDistributionsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.distribution_list
    import capo_lightsail.types.string


class GetDistributionsResult(TypedDict, closed=True):
    distributions: NotRequired[
        "capo_lightsail.types.distribution_list.DistributionList"
    ]
    """<p>An array of objects that describe your distributions.</p>"""
    next_page_token: NotRequired["capo_lightsail.types.string.string"]
    """<p>The token to advance to the next page of results from your request.</p> <p>A next page token is not returned if there are no more results to display.</p> <p>To get the next page of results, perform another <code>GetDistributions</code> request and specify the next page token using the <code>pageToken</code> parameter.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDistributionsResult:
    out: GetDistributionsResult = {}  # type: ignore[typeddict-item]
    if data.get("distributions") is not None:
        import capo_lightsail.types.distribution_list

        out["distributions"] = (
            capo_lightsail.types.distribution_list._deserialize_aws_json_1_1(
                data["distributions"]
            )
        )
    if data.get("nextPageToken") is not None:
        out["next_page_token"] = data["nextPageToken"]
    return out
