"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ListTermsAssociationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type
    import capo_cognito_identity_provider.types.terms_association_list_type


class ListTermsAssociationsResponse(TypedDict, closed=True):
    terms_associations: "capo_cognito_identity_provider.types.terms_association_list_type.TermsAssociationListType"
    """<p>The assignments between the requested terms documents and the app clients that display them.</p>"""
    next_token: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The identifier that Amazon Cognito returned with the previous request to this operation. When you include a pagination token in your request, Amazon Cognito returns the next set of items in the list. By use of this token, you can paginate through the full list of items.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListTermsAssociationsResponse) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.terms_association_list_type

    out["TermsAssociations"] = (
        capo_cognito_identity_provider.types.terms_association_list_type.serialize_aws_json_1_1(
            value["terms_associations"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListTermsAssociationsResponse:
    out: ListTermsAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TermsAssociations") is not None:
        import capo_cognito_identity_provider.types.terms_association_list_type

        out["terms_associations"] = (
            capo_cognito_identity_provider.types.terms_association_list_type.deserialize_aws_json_1_1(
                data["TermsAssociations"]
            )
        )
    else:
        out["terms_associations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def redact_sensitive(value: ListTermsAssociationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "terms_associations" in value:
        import capo_cognito_identity_provider.types.terms_association_list_type

        out["terms_associations"] = (
            capo_cognito_identity_provider.types.terms_association_list_type.redact_sensitive(
                value["terms_associations"]
            )
        )
    return out
