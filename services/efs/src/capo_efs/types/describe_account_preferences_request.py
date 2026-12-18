"""Generated from Smithy shape ``com.amazonaws.efs#DescribeAccountPreferencesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_efs.types.max_results
    import capo_efs.types.token


class DescribeAccountPreferencesRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_efs.types.token.Token"]
    """<p>(Optional) You can use <code>NextToken</code> in a subsequent request to fetch the next page of Amazon Web Services account preferences if the response payload was paginated.</p>"""
    max_results: NotRequired["capo_efs.types.max_results.MaxResults"]
    """<p>(Optional) When retrieving account preferences, you can optionally specify the <code>MaxItems</code> parameter to limit the number of objects returned in a response. The default value is 100. </p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeAccountPreferencesRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeAccountPreferencesRequest:
    out: DescribeAccountPreferencesRequest = {}  # type: ignore[typeddict-item]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    return out
