"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListTrailsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.string
    import capo_cloudtrail.types.trails


class ListTrailsResponse(TypedDict, closed=True):
    trails: NotRequired["capo_cloudtrail.types.trails.Trails"]
    """<p>Returns the name, ARN, and home Region of trails in the current account.</p>"""
    next_token: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The token to use to get the next page of results after a previous API call. If the token does not appear, there are no more results to return. The token must be passed in with the same parameters as the previous call. For example, if the original call specified an AttributeKey of 'Username' with a value of 'root', the call with NextToken should include those same parameters.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTrailsResponse:
    out: ListTrailsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Trails") is not None:
        import capo_cloudtrail.types.trails

        out["trails"] = capo_cloudtrail.types.trails._deserialize_aws_json_1_1(
            data["Trails"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
