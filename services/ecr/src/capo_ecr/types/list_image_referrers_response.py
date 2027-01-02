"""Generated from Smithy shape ``com.amazonaws.ecr#ListImageReferrersResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.image_referrer_list
    import capo_ecr.types.next_token


class ListImageReferrersResponse(TypedDict, closed=True):
    referrers: NotRequired["capo_ecr.types.image_referrer_list.ImageReferrerList"]
    """<p>The list of artifacts associated with the subject image.</p>"""
    next_token: NotRequired["capo_ecr.types.next_token.NextToken"]
    """<p>The <code>nextToken</code> value to include in a future <code>ListImageReferrers</code> request. When the results of a <code>ListImageReferrers</code> request exceed <code>maxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListImageReferrersResponse:
    out: ListImageReferrersResponse = {}  # type: ignore[typeddict-item]
    if data.get("referrers") is not None:
        import capo_ecr.types.image_referrer_list

        out["referrers"] = capo_ecr.types.image_referrer_list._deserialize_aws_json_1_1(
            data["referrers"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
