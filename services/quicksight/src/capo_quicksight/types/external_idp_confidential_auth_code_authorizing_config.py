"""Generated from Smithy shape ``com.amazonaws.quicksight#ExternalIdpConfidentialAuthCodeAuthorizingConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.external_idp_confidential_client_secret_list
    import capo_quicksight.types.o_auth_application_client_id
    import capo_quicksight.types.uri


class ExternalIdpConfidentialAuthCodeAuthorizingConfig(TypedDict, closed=True):
    client_id: (
        "capo_quicksight.types.o_auth_application_client_id.OAuthApplicationClientId"
    )
    """<p>The OAuth 2.0 client ID.</p>"""
    issuer_url: "capo_quicksight.types.uri.Uri"
    """<p>The issuer URL of the external OpenID Connect IdP.</p>"""
    client_secrets: NotRequired[
        "capo_quicksight.types.external_idp_confidential_client_secret_list.ExternalIdpConfidentialClientSecretList"
    ]
    """<p>The client secrets of the confidential client, with the Amazon Web Services Secrets Manager ARN for each Region. Secret values are never included.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ExternalIdpConfidentialAuthCodeAuthorizingConfig) -> dict:
    out: dict = {}
    out["ClientId"] = value["client_id"]
    out["IssuerUrl"] = value["issuer_url"]
    if "client_secrets" in value:
        import capo_quicksight.types.external_idp_confidential_client_secret_list

        out["ClientSecrets"] = (
            capo_quicksight.types.external_idp_confidential_client_secret_list.serialize_json(
                value["client_secrets"]
            )
        )
    return out


def deserialize_json(data: dict) -> ExternalIdpConfidentialAuthCodeAuthorizingConfig:
    out: ExternalIdpConfidentialAuthCodeAuthorizingConfig = {}  # type: ignore[typeddict-item]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    else:
        out["client_id"] = ""
    if data.get("IssuerUrl") is not None:
        out["issuer_url"] = data["IssuerUrl"]
    else:
        out["issuer_url"] = ""
    if data.get("ClientSecrets") is not None:
        import capo_quicksight.types.external_idp_confidential_client_secret_list

        out["client_secrets"] = (
            capo_quicksight.types.external_idp_confidential_client_secret_list.deserialize_json(
                data["ClientSecrets"]
            )
        )
    return out
