"""Generated from Smithy shape ``com.amazonaws.quicksight#ListIdentityPropagationConfigsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.authorized_targets_by_services
    import capo_quicksight.types.status_code
    import capo_quicksight.types.string


class ListIdentityPropagationConfigsResponse(TypedDict, closed=True):
    services: NotRequired[
        "capo_quicksight.types.authorized_targets_by_services.AuthorizedTargetsByServices"
    ]
    """<p>A list of services and their authorized targets that the Quick Sight IAM Identity Center application can access.</p>"""
    next_token: NotRequired["capo_quicksight.types.string.String"]
    """<p>The token for the next set of results, or null if there are no more results.</p>"""
    status: "capo_quicksight.types.status_code.StatusCode"
    """<p>The HTTP status of the request.</p>"""
    request_id: NotRequired["capo_quicksight.types.string.String"]
    """<p>The Amazon Web Services request ID for this operation.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIdentityPropagationConfigsResponse:
    out: ListIdentityPropagationConfigsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Services") is not None:
        import capo_quicksight.types.authorized_targets_by_services

        out["services"] = (
            capo_quicksight.types.authorized_targets_by_services._deserialize_json(
                data["Services"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    return out
