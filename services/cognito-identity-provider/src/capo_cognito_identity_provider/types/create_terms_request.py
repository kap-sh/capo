"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#CreateTermsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.links_type
    import capo_cognito_identity_provider.types.optional_client_id_type
    import capo_cognito_identity_provider.types.terms_enforcement_type
    import capo_cognito_identity_provider.types.terms_name_type
    import capo_cognito_identity_provider.types.terms_source_type
    import capo_cognito_identity_provider.types.user_pool_id_type


class CreateTermsRequest(TypedDict, closed=True):
    user_pool_id: (
        "capo_cognito_identity_provider.types.user_pool_id_type.UserPoolIdType"
    )
    """<p>The ID of the user pool where you want to create terms documents.</p>"""
    client_id: NotRequired[
        "capo_cognito_identity_provider.types.optional_client_id_type.OptionalClientIdType"
    ]
    """<p>The ID of the app client that you want to display the new terms documents. Must be an app client in the requested user pool.</p> <p>When you omit this parameter, Amazon Cognito creates the terms documents without an app client. Assign them to app clients later with .</p>"""
    terms_name: "capo_cognito_identity_provider.types.terms_name_type.TermsNameType"
    """<p>A friendly name for the document that you want to create in the current request. Must begin with <code>terms-of-use</code> or <code>privacy-policy</code> as identification of the document type. Provide URLs for both <code>terms-of-use</code> and <code>privacy-policy</code> in separate requests.</p>"""
    terms_source: (
        "capo_cognito_identity_provider.types.terms_source_type.TermsSourceType"
    )
    """<p>This parameter is reserved for future use and currently accepts only one value.</p>"""
    enforcement: "capo_cognito_identity_provider.types.terms_enforcement_type.TermsEnforcementType"
    """<p>This parameter is reserved for future use and currently accepts only one value.</p>"""
    links: NotRequired["capo_cognito_identity_provider.types.links_type.LinksType"]
    """<p>A map of URLs to languages. For each localized language that will view the requested <code>TermsName</code>, assign a URL. A selection of <code>cognito:default</code> displays for all languages that don't have a language-specific URL.</p> <p>For example, <code>"cognito:default": "https://terms.example.com", "cognito:spanish": "https://terms.example.com/es"</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CreateTermsRequest) -> dict:
    out: dict = {}
    out["UserPoolId"] = value["user_pool_id"]
    if "client_id" in value:
        out["ClientId"] = value["client_id"]
    out["TermsName"] = value["terms_name"]
    import capo_cognito_identity_provider.types.terms_source_type

    out["TermsSource"] = (
        capo_cognito_identity_provider.types.terms_source_type._serialize_aws_json_1_1(
            value["terms_source"]
        )
    )
    import capo_cognito_identity_provider.types.terms_enforcement_type

    out["Enforcement"] = (
        capo_cognito_identity_provider.types.terms_enforcement_type._serialize_aws_json_1_1(
            value["enforcement"]
        )
    )
    if "links" in value:
        import capo_cognito_identity_provider.types.links_type

        out["Links"] = (
            capo_cognito_identity_provider.types.links_type._serialize_aws_json_1_1(
                value["links"]
            )
        )
    return out
