"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ListEntityCoveragesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.account_id
    import capo_network_security_manager.types.arn
    import capo_network_security_manager.types.max_results
    import capo_network_security_manager.types.next_token


class ListEntityCoveragesInput(TypedDict, closed=True):
    entity_arn: "capo_network_security_manager.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the Network Security Manager entity to list covered resources for. The ARN must not include a <code>:DRAFT</code> qualifier.</p>"""
    resource_owner_account_id: NotRequired[
        "capo_network_security_manager.types.account_id.AccountId"
    ]
    """<p>Filters the results to the protected resources owned by the specified AWS account.</p>"""
    max_results: NotRequired[
        "capo_network_security_manager.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return in a single call. Valid range: 1–100. The default value is 100. To retrieve the remaining results, use the returned <code>nextToken</code> value in a subsequent call.</p>"""
    next_token: NotRequired["capo_network_security_manager.types.next_token.NextToken"]
    """<p>The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEntityCoveragesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListEntityCoveragesInput:
    out: ListEntityCoveragesInput = {}  # type: ignore[typeddict-item]
    if data.get("entityArn") is not None:
        out["entity_arn"] = data["entityArn"]
    else:
        out["entity_arn"] = ""
    if data.get("resourceOwnerAccountId") is not None:
        out["resource_owner_account_id"] = data["resourceOwnerAccountId"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
