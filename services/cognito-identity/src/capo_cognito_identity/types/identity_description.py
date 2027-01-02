"""Generated from Smithy shape ``com.amazonaws.cognitoidentity#IdentityDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity.types.date_type
    import capo_cognito_identity.types.identity_id
    import capo_cognito_identity.types.logins_list


class IdentityDescription(TypedDict, closed=True):
    identity_id: NotRequired["capo_cognito_identity.types.identity_id.IdentityId"]
    """<p>A unique identifier in the format REGION:GUID.</p>"""
    logins: NotRequired["capo_cognito_identity.types.logins_list.LoginsList"]
    """<p>The provider names.</p>"""
    creation_date: NotRequired["capo_cognito_identity.types.date_type.DateType"]
    """<p>Date on which the identity was created.</p>"""
    last_modified_date: NotRequired["capo_cognito_identity.types.date_type.DateType"]
    """<p>Date on which the identity was last modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> IdentityDescription:
    out: IdentityDescription = {}  # type: ignore[typeddict-item]
    if data.get("IdentityId") is not None:
        out["identity_id"] = data["IdentityId"]
    if data.get("Logins") is not None:
        import capo_cognito_identity.types.logins_list

        out["logins"] = (
            capo_cognito_identity.types.logins_list._deserialize_aws_json_1_1(
                data["Logins"]
            )
        )
    if data.get("CreationDate") is not None:
        import capo_cognito_identity.types.date_type

        out["creation_date"] = (
            capo_cognito_identity.types.date_type._deserialize_aws_json_1_1(
                data["CreationDate"]
            )
        )
    if data.get("LastModifiedDate") is not None:
        import capo_cognito_identity.types.date_type

        out["last_modified_date"] = (
            capo_cognito_identity.types.date_type._deserialize_aws_json_1_1(
                data["LastModifiedDate"]
            )
        )
    return out
