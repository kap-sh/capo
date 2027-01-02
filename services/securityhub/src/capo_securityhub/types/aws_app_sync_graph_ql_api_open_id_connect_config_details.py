"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsAppSyncGraphQlApiOpenIdConnectConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.long
    import capo_securityhub.types.non_empty_string


class AwsAppSyncGraphQlApiOpenIdConnectConfigDetails(TypedDict, closed=True):
    auth_tt_l: NotRequired["capo_securityhub.types.long.Long"]
    """<p> The number of milliseconds that a token is valid after being authenticated. </p>"""
    client_id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The client identifier of the relying party at the OpenID identity provider. This identifier is typically obtained when the relying party is registered with the OpenID identity provider. You can specify a regular expression so that AppSync can validate against multiple client identifiers at a time. </p>"""
    iat_tt_l: NotRequired["capo_securityhub.types.long.Long"]
    """<p> The number of milliseconds that a token is valid after it's issued to a user. </p>"""
    issuer: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The issuer for the OIDC configuration. The issuer returned by discovery must exactly match the value of <code>iss</code> in the ID token. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsAppSyncGraphQlApiOpenIdConnectConfigDetails) -> dict:
    out: dict = {}
    if "auth_tt_l" in value:
        out["AuthTtL"] = value["auth_tt_l"]
    if "client_id" in value:
        out["ClientId"] = value["client_id"]
    if "iat_tt_l" in value:
        out["IatTtL"] = value["iat_tt_l"]
    if "issuer" in value:
        out["Issuer"] = value["issuer"]
    return out


def _deserialize_json(data: dict) -> AwsAppSyncGraphQlApiOpenIdConnectConfigDetails:
    out: AwsAppSyncGraphQlApiOpenIdConnectConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("AuthTtL") is not None:
        out["auth_tt_l"] = data["AuthTtL"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("IatTtL") is not None:
        out["iat_tt_l"] = data["IatTtL"]
    if data.get("Issuer") is not None:
        out["issuer"] = data["Issuer"]
    return out
