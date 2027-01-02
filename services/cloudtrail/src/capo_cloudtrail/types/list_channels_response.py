"""Generated from Smithy shape ``com.amazonaws.cloudtrail#ListChannelsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.channels
    import capo_cloudtrail.types.pagination_token


class ListChannelsResponse(TypedDict, closed=True):
    channels: NotRequired["capo_cloudtrail.types.channels.Channels"]
    """<p> The list of channels in the account. </p>"""
    next_token: NotRequired["capo_cloudtrail.types.pagination_token.PaginationToken"]
    """<p>The token to use to get the next page of results after a previous API call.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListChannelsResponse:
    out: ListChannelsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Channels") is not None:
        import capo_cloudtrail.types.channels

        out["channels"] = capo_cloudtrail.types.channels._deserialize_aws_json_1_1(
            data["Channels"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
