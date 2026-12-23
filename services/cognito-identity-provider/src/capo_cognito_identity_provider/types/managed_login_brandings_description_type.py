"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ManagedLoginBrandingsDescriptionType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.boolean_type
    import capo_cognito_identity_provider.types.date_type
    import capo_cognito_identity_provider.types.managed_login_branding_id_type
    import capo_cognito_identity_provider.types.managed_login_branding_name_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class ManagedLoginBrandingsDescriptionType(TypedDict, closed=True):
    managed_login_branding_id: NotRequired[
        "capo_cognito_identity_provider.types.managed_login_branding_id_type.ManagedLoginBrandingIdType"
    ]
    """<p>The ID of the branding style.</p>"""
    managed_login_branding_name: NotRequired[
        "capo_cognito_identity_provider.types.managed_login_branding_name_type.ManagedLoginBrandingNameType"
    ]
    """<p>The friendly name of the branding style.</p>"""
    user_pool_id: NotRequired[
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    ]
    """<p>The ID of the user pool that contains the branding style.</p>"""
    use_cognito_provided_values: (
        "capo_cognito_identity_provider.types.boolean_type.BooleanType"
    )
    """<p>Specifies whether the style applies the default branding style options that are managed by Amazon Cognito.</p>"""
    creation_date: NotRequired[
        "capo_cognito_identity_provider.types.date_type.DateType"
    ]
    """<p>The date and time when the item was created. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""
    last_modified_date: NotRequired[
        "capo_cognito_identity_provider.types.date_type.DateType"
    ]
    """<p>The date and time when the item was modified. Amazon Cognito returns this timestamp in UNIX epoch time format. Your SDK might render the output in a human-readable format like ISO 8601 or a Java <code>Date</code> object.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ManagedLoginBrandingsDescriptionType) -> dict:
    out: dict = {}
    if "managed_login_branding_id" in value:
        out["ManagedLoginBrandingId"] = value["managed_login_branding_id"]
    if "managed_login_branding_name" in value:
        out["ManagedLoginBrandingName"] = value["managed_login_branding_name"]
    if "user_pool_id" in value:
        out["UserPoolId"] = value["user_pool_id"]
    out["UseCognitoProvidedValues"] = value.get("use_cognito_provided_values", False)
    if "creation_date" in value:
        import capo_cognito_identity_provider.types.date_type

        out["CreationDate"] = (
            capo_cognito_identity_provider.types.date_type.serialize_aws_json_1_1(
                value["creation_date"]
            )
        )
    if "last_modified_date" in value:
        import capo_cognito_identity_provider.types.date_type

        out["LastModifiedDate"] = (
            capo_cognito_identity_provider.types.date_type.serialize_aws_json_1_1(
                value["last_modified_date"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ManagedLoginBrandingsDescriptionType:
    out: ManagedLoginBrandingsDescriptionType = {}  # type: ignore[typeddict-item]
    if data.get("ManagedLoginBrandingId") is not None:
        out["managed_login_branding_id"] = data["ManagedLoginBrandingId"]
    if data.get("ManagedLoginBrandingName") is not None:
        out["managed_login_branding_name"] = data["ManagedLoginBrandingName"]
    if data.get("UserPoolId") is not None:
        out["user_pool_id"] = data["UserPoolId"]
    if data.get("UseCognitoProvidedValues") is not None:
        out["use_cognito_provided_values"] = data["UseCognitoProvidedValues"]
    else:
        out["use_cognito_provided_values"] = False
    if data.get("CreationDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["creation_date"] = (
            capo_cognito_identity_provider.types.date_type.deserialize_aws_json_1_1(
                data["CreationDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_cognito_identity_provider.types.date_type

        out["last_modified_date"] = (
            capo_cognito_identity_provider.types.date_type.deserialize_aws_json_1_1(
                data["LastModifiedDate"]
            )
        )
    return out
