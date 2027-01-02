"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#GetIdentityPoolRolesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.identity_pool_id
    import capo_cognito_identity.types.role_mapping_map
    import capo_cognito_identity.types.roles_map


class GetIdentityPoolRolesResponse(TypedDict, closed=True):
    identity_pool_id: NotRequired[
        "capo_cognito_identity.types.identity_pool_id.IdentityPoolId"
    ]
    """<p>An identity pool ID in the format REGION:GUID.</p>"""
    roles: NotRequired["capo_cognito_identity.types.roles_map.RolesMap"]
    """<p>The map of roles associated with this pool. Currently only authenticated and unauthenticated roles are supported.</p>"""
    role_mappings: NotRequired[
        "capo_cognito_identity.types.role_mapping_map.RoleMappingMap"
    ]
    """<p>How users for a specific identity provider are to mapped to roles. This is a String-to-<a>RoleMapping</a> object map. The string identifies the identity provider, for example, <code>graph.facebook.com</code> or <code>cognito-idp.us-east-1.amazonaws.com/us-east-1_abcdefghi:app_client_id</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetIdentityPoolRolesResponse:
    out: GetIdentityPoolRolesResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityPoolId") is not None:
        out["identity_pool_id"] = data["IdentityPoolId"]
    if data.get("Roles") is not None:
        import capo_cognito_identity.types.roles_map

        out["roles"] = capo_cognito_identity.types.roles_map._deserialize_aws_json_1_1(
            data["Roles"]
        )
    if data.get("RoleMappings") is not None:
        import capo_cognito_identity.types.role_mapping_map

        out["role_mappings"] = (
            capo_cognito_identity.types.role_mapping_map._deserialize_aws_json_1_1(
                data["RoleMappings"]
            )
        )
    return out
