"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#UpdateManagedLoginBrandingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.managed_login_branding_type


class UpdateManagedLoginBrandingResponse(TypedDict, closed=True):
    managed_login_branding: NotRequired[
        "capo_cognito_identity_provider.types.managed_login_branding_type.ManagedLoginBrandingType"
    ]
    """<p>The details of the branding style that you updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateManagedLoginBrandingResponse:
    out: UpdateManagedLoginBrandingResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedLoginBranding") is not None:
        import capo_cognito_identity_provider.types.managed_login_branding_type

        out["managed_login_branding"] = (
            capo_cognito_identity_provider.types.managed_login_branding_type._deserialize_aws_json_1_1(
                data["ManagedLoginBranding"]
            )
        )
    return out
