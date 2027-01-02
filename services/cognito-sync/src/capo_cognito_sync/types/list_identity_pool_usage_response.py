"""Generated from Smithy shape ``com.amazonaws.cognitosync#ListIdentityPoolUsageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_sync.types.identity_pool_usage_list
    import capo_cognito_sync.types.integer
    import capo_cognito_sync.types.string


class ListIdentityPoolUsageResponse(TypedDict, closed=True):
    identity_pool_usages: NotRequired[
        "capo_cognito_sync.types.identity_pool_usage_list.IdentityPoolUsageList"
    ]
    """Usage information for the identity pools."""
    max_results: "capo_cognito_sync.types.integer.Integer"
    """The maximum number of results to be returned."""
    count: "capo_cognito_sync.types.integer.Integer"
    """Total number of identities for the identity pool."""
    next_token: NotRequired["capo_cognito_sync.types.string.String"]
    """A pagination token for obtaining the next page of results."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIdentityPoolUsageResponse:
    out: ListIdentityPoolUsageResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolUsages") is not None:
        import capo_cognito_sync.types.identity_pool_usage_list

        out["identity_pool_usages"] = (
            capo_cognito_sync.types.identity_pool_usage_list._deserialize_json(
                data["IdentityPoolUsages"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    else:
        out["max_results"] = 0
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
