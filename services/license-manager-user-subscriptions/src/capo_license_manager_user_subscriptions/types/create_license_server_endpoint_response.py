"""Generated from Smithy shape ``com.amazonaws.licensemanagerusersubscriptions#CreateLicenseServerEndpointResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_license_manager_user_subscriptions.types.arn


class CreateLicenseServerEndpointResponse(TypedDict, closed=True):
    identity_provider_arn: NotRequired[
        "capo_license_manager_user_subscriptions.types.arn.Arn"
    ]
    """<p>The Amazon Resource Name (ARN) of the identity provider specified in the request.</p>"""
    license_server_endpoint_arn: NotRequired[
        "capo_license_manager_user_subscriptions.types.arn.Arn"
    ]
    """<p>The ARN of the <code>LicenseServerEndpoint</code> resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateLicenseServerEndpointResponse:
    out: CreateLicenseServerEndpointResponse = {}  # type: ignore[typeddict-item]
    if data.get("IdentityProviderArn") is not None:
        out["identity_provider_arn"] = data["IdentityProviderArn"]
    if data.get("LicenseServerEndpointArn") is not None:
        out["license_server_endpoint_arn"] = data["LicenseServerEndpointArn"]
    return out
