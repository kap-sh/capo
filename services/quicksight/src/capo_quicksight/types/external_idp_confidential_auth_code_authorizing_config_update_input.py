"""Generated from Smithy shape ``com.amazonaws.quicksight#ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.o_auth_application_client_id
    import capo_quicksight.types.uri


class ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput(
    TypedDict, closed=True
):
    client_id: (
        "capo_quicksight.types.o_auth_application_client_id.OAuthApplicationClientId"
    )
    """<p>The OAuth 2.0 client ID.</p>"""
    issuer_url: "capo_quicksight.types.uri.Uri"
    """<p>The issuer URL of the external OpenID Connect IdP.</p>"""


# --- restJson1 ser/de ---
def serialize_json(
    value: ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput,
) -> dict:
    out: dict = {}
    out["ClientId"] = value["client_id"]
    out["IssuerUrl"] = value["issuer_url"]
    return out


def deserialize_json(
    data: dict,
) -> ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput:
    out: ExternalIdpConfidentialAuthCodeAuthorizingConfigUpdateInput = {}  # type: ignore[typeddict-item]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    else:
        out["client_id"] = ""
    if data.get("IssuerUrl") is not None:
        out["issuer_url"] = data["IssuerUrl"]
    else:
        out["issuer_url"] = ""
    return out
