"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AssociateManagedLoginBrandingResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.managed_login_branding_association_type


class AssociateManagedLoginBrandingResponse(TypedDict, closed=True):
    managed_login_branding_association: "capo_cognito_identity_provider.types.managed_login_branding_association_type.ManagedLoginBrandingAssociationType"
    """<p>The details of the assignment between the branding style and the app client.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociateManagedLoginBrandingResponse) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.managed_login_branding_association_type

    out["ManagedLoginBrandingAssociation"] = (
        capo_cognito_identity_provider.types.managed_login_branding_association_type.serialize_aws_json_1_1(
            value["managed_login_branding_association"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociateManagedLoginBrandingResponse:
    out: AssociateManagedLoginBrandingResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedLoginBrandingAssociation") is not None:
        import capo_cognito_identity_provider.types.managed_login_branding_association_type

        out["managed_login_branding_association"] = (
            capo_cognito_identity_provider.types.managed_login_branding_association_type.deserialize_aws_json_1_1(
                data["ManagedLoginBrandingAssociation"]
            )
        )
    else:
        raise DeserializationError(
            "AssociateManagedLoginBrandingResponse.managed_login_branding_association required"
        )
    return out


def redact_sensitive(value: AssociateManagedLoginBrandingResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managed_login_branding_association" in value:
        import capo_cognito_identity_provider.types.managed_login_branding_association_type

        out["managed_login_branding_association"] = (
            capo_cognito_identity_provider.types.managed_login_branding_association_type.redact_sensitive(
                value["managed_login_branding_association"]
            )
        )
    return out
