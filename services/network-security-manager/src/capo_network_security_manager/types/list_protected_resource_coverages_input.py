"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ListProtectedResourceCoveragesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.arn
    import capo_network_security_manager.types.max_results
    import capo_network_security_manager.types.next_token
    import capo_network_security_manager.types.service_resource_type


class ListProtectedResourceCoveragesInput(TypedDict, closed=True):
    resource_arn: "capo_network_security_manager.types.arn.Arn"
    """<p>The Amazon Resource Name (ARN) of the protected resource to list coverage for. You must own the resource.</p>"""
    entity_type: NotRequired[
        "capo_network_security_manager.types.service_resource_type.ServiceResourceType"
    ]
    """<p>Filters the results by the type of the entity that covers the resource. The only supported value is <code>Policy</code>.</p>"""
    max_results: NotRequired[
        "capo_network_security_manager.types.max_results.MaxResults"
    ]
    """<p>The maximum number of results to return in a single call. Valid range: 1–100. The default value is 100. To retrieve the remaining results, use the returned <code>nextToken</code> value in a subsequent call.</p>"""
    next_token: NotRequired["capo_network_security_manager.types.next_token.NextToken"]
    """<p>The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListProtectedResourceCoveragesInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListProtectedResourceCoveragesInput:
    out: ListProtectedResourceCoveragesInput = {}  # type: ignore[typeddict-item]
    if data.get("resourceArn") is not None:
        out["resource_arn"] = data["resourceArn"]
    else:
        out["resource_arn"] = ""
    if data.get("entityType") is not None:
        import capo_network_security_manager.types.service_resource_type

        out["entity_type"] = (
            capo_network_security_manager.types.service_resource_type.deserialize_json(
                data["entityType"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
