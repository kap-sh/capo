"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#ListIdentityPoolsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_pools_list
    import capo_cognito_identity.types.pagination_key


class ListIdentityPoolsResponse(TypedDict, closed=True):
    identity_pools: NotRequired[
        "capo_cognito_identity.types.identity_pools_list.IdentityPoolsList"
    ]
    """<p>The identity pools returned by the ListIdentityPools action.</p>"""
    next_token: NotRequired["capo_cognito_identity.types.pagination_key.PaginationKey"]
    """<p>A pagination token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListIdentityPoolsResponse:
    out: ListIdentityPoolsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPools") is not None:
        import capo_cognito_identity.types.identity_pools_list

        out["identity_pools"] = (
            capo_cognito_identity.types.identity_pools_list._deserialize_aws_json_1_1(
                data["IdentityPools"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
