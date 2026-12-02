"""Generated from Smithy shape ``com.amazonaws.quicksight#ExternalIdpConfidentialAuthCodeAuthorizingConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.idp_client_secret_input
    import capo_quicksight.types.o_auth_application_client_id
    import capo_quicksight.types.uri


class ExternalIdpConfidentialAuthCodeAuthorizingConfigInput(TypedDict, closed=True):
    client_id: (
        "capo_quicksight.types.o_auth_application_client_id.OAuthApplicationClientId"
    )
    """<p>The OAuth 2.0 client ID.</p>"""
    issuer_url: "capo_quicksight.types.uri.Uri"
    """<p>The issuer URL of the external OpenID Connect IdP.</p>"""
    client_secret: "capo_quicksight.types.idp_client_secret_input.IdpClientSecretInput"
    """<p>The first client secret of the confidential client.</p>"""


# --- restJson1 ser/de ---
def serialize_json(
    value: ExternalIdpConfidentialAuthCodeAuthorizingConfigInput,
) -> dict:
    out: dict = {}
    out["ClientId"] = value["client_id"]
    out["IssuerUrl"] = value["issuer_url"]
    import capo_quicksight.types.idp_client_secret_input

    out["ClientSecret"] = capo_quicksight.types.idp_client_secret_input.serialize_json(
        value["client_secret"]
    )
    return out


def deserialize_json(
    data: dict,
) -> ExternalIdpConfidentialAuthCodeAuthorizingConfigInput:
    out: ExternalIdpConfidentialAuthCodeAuthorizingConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    else:
        out["client_id"] = ""
    if data.get("IssuerUrl") is not None:
        out["issuer_url"] = data["IssuerUrl"]
    else:
        out["issuer_url"] = ""
    if data.get("ClientSecret") is not None:
        import capo_quicksight.types.idp_client_secret_input

        out["client_secret"] = (
            capo_quicksight.types.idp_client_secret_input.deserialize_json(
                data["ClientSecret"]
            )
        )
    else:
        raise DeserializationError(
            "ExternalIdpConfidentialAuthCodeAuthorizingConfigInput.client_secret required"
        )
    return out
