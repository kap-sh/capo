"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AssociateTermsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.terms_association_type


class AssociateTermsResponse(TypedDict, closed=True):
    terms_association: "capo_cognito_identity_provider.types.terms_association_type.TermsAssociationType"
    """<p>The details of the assignment between the terms documents and the app client.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AssociateTermsResponse) -> dict:
    out: dict = {}
    import capo_cognito_identity_provider.types.terms_association_type

    out["TermsAssociation"] = (
        capo_cognito_identity_provider.types.terms_association_type.serialize_aws_json_1_1(
            value["terms_association"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> AssociateTermsResponse:
    out: AssociateTermsResponse = {}  # type: ignore[typeddict-item]
    if data.get("TermsAssociation") is not None:
        import capo_cognito_identity_provider.types.terms_association_type

        out["terms_association"] = (
            capo_cognito_identity_provider.types.terms_association_type.deserialize_aws_json_1_1(
                data["TermsAssociation"]
            )
        )
    else:
        raise DeserializationError("AssociateTermsResponse.terms_association required")
    return out


def redact_sensitive(value: AssociateTermsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "terms_association" in value:
        import capo_cognito_identity_provider.types.terms_association_type

        out["terms_association"] = (
            capo_cognito_identity_provider.types.terms_association_type.redact_sensitive(
                value["terms_association"]
            )
        )
    return out
