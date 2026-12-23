"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListManagedLoginBrandingAssociationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.managed_login_branding_association_list_type
    import capo_cognito_identity_provider.types.string_type


class ListManagedLoginBrandingAssociationsResponse(TypedDict, closed=True):
    managed_login_branding_associations: "capo_cognito_identity_provider.types.managed_login_branding_association_list_type.ManagedLoginBrandingAssociationListType"
    """<p>The assignments between the requested branding style and the app clients that display it.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListManagedLoginBrandingAssociationsResponse) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.managed_login_branding_association_list_type

    out["ManagedLoginBrandingAssociations"] = (
        capo_cognito_identity_provider.types.managed_login_branding_association_list_type.serialize_aws_json_1_1(
            value["managed_login_branding_associations"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(
    data: dict,
) -> ListManagedLoginBrandingAssociationsResponse:
    out: ListManagedLoginBrandingAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ManagedLoginBrandingAssociations") is not None:
        import capo_cognito_identity_provider.types.managed_login_branding_association_list_type

        out["managed_login_branding_associations"] = (
            capo_cognito_identity_provider.types.managed_login_branding_association_list_type.deserialize_aws_json_1_1(
                data["ManagedLoginBrandingAssociations"]
            )
        )
    else:
        out["managed_login_branding_associations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(
    value: ListManagedLoginBrandingAssociationsResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "managed_login_branding_associations" in value:
        import capo_cognito_identity_provider.types.managed_login_branding_association_list_type

        out["managed_login_branding_associations"] = (
            capo_cognito_identity_provider.types.managed_login_branding_association_list_type.redact_sensitive(
                value["managed_login_branding_associations"]
            )
        )
    return out
