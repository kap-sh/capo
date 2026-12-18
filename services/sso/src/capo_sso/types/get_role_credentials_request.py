"""Generated from Smithy shape ``com.amazonaws.sso#GetRoleCredentialsRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_sso.types.access_token_type
    import capo_sso.types.account_id_type
    import capo_sso.types.role_name_type


class GetRoleCredentialsRequest(TypedDict, closed=True):
    role_name: "capo_sso.types.role_name_type.RoleNameType"
    """<p>The friendly name of the role that is assigned to the user.</p>"""
    account_id: "capo_sso.types.account_id_type.AccountIdType"
    """<p>The identifier for the AWS account that is assigned to the user.</p>"""
    access_token: "capo_sso.types.access_token_type.AccessTokenType"
    """<p>The token issued by the <code>CreateToken</code> API call. For more information, see <a href="https://docs.aws.amazon.com/singlesignon/latest/OIDCAPIReference/API_CreateToken.html">CreateToken</a> in the <i>IAM Identity Center OIDC API Reference Guide</i>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetRoleCredentialsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetRoleCredentialsRequest:
    out: GetRoleCredentialsRequest = {}  # type: ignore[typeddict-item]
    if data.get("roleName") is not None:
        out["role_name"] = data["roleName"]
    else:
        out["role_name"] = ""
    if data.get("accountId") is not None:
        out["account_id"] = data["accountId"]
    else:
        out["account_id"] = ""
    return out


def redact_sensitive(value: GetRoleCredentialsRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
