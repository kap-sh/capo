"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#ListIdentitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.identities_list
    import capo_cognito_identity.types.identity_pool_id
    import capo_cognito_identity.types.pagination_key


class ListIdentitiesResponse(TypedDict, closed=True):
    identity_pool_id: NotRequired[
        "capo_cognito_identity.types.identity_pool_id.IdentityPoolId"
    ]
    """<p>An identity pool ID in the format REGION:GUID.</p>"""
    identities: NotRequired[
        "capo_cognito_identity.types.identities_list.IdentitiesList"
    ]
    """<p>An object containing a set of identities and associated mappings.</p>"""
    next_token: NotRequired["capo_cognito_identity.types.pagination_key.PaginationKey"]
    """<p>A pagination token.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListIdentitiesResponse:
    out: ListIdentitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolId") is not None:
        out["identity_pool_id"] = data["IdentityPoolId"]
    if data.get("Identities") is not None:
        import capo_cognito_identity.types.identities_list

        out["identities"] = (
            capo_cognito_identity.types.identities_list._deserialize_aws_json_1_1(
                data["Identities"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
