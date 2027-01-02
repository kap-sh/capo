"""Generated from Smithy shape ``com.amazonaws.chime#User``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_chime.types.alexa_for_business_metadata
    import capo_chime.types.email_address
    import capo_chime.types.invite_status
    import capo_chime.types.iso8601_timestamp
    import capo_chime.types.license
    import capo_chime.types.registration_status
    import capo_chime.types.sensitive_string
    import capo_chime.types.string
    import capo_chime.types.user_type


class User(TypedDict, closed=True):
    user_id: "capo_chime.types.string.String"
    """<p>The user ID.</p>"""
    account_id: NotRequired["capo_chime.types.string.String"]
    """<p>The Amazon Chime account ID.</p>"""
    primary_email: NotRequired["capo_chime.types.email_address.EmailAddress"]
    """<p>The primary email address of the user.</p>"""
    primary_provisioned_number: NotRequired[
        "capo_chime.types.sensitive_string.SensitiveString"
    ]
    """<p>The primary phone number associated with the user.</p>"""
    display_name: NotRequired["capo_chime.types.sensitive_string.SensitiveString"]
    """<p>The display name of the user.</p>"""
    license_type: NotRequired["capo_chime.types.license.License"]
    """<p>The license type for the user.</p>"""
    user_type: NotRequired["capo_chime.types.user_type.UserType"]
    """<p>The user type.</p>"""
    user_registration_status: NotRequired[
        "capo_chime.types.registration_status.RegistrationStatus"
    ]
    """<p>The user registration status.</p>"""
    user_invitation_status: NotRequired["capo_chime.types.invite_status.InviteStatus"]
    """<p>The user invite status.</p>"""
    registered_on: NotRequired["capo_chime.types.iso8601_timestamp.Iso8601Timestamp"]
    """<p>Date and time when the user is registered, in ISO 8601 format.</p>"""
    invited_on: NotRequired["capo_chime.types.iso8601_timestamp.Iso8601Timestamp"]
    """<p>Date and time when the user is invited to the Amazon Chime account, in ISO 8601 format.</p>"""
    alexa_for_business_metadata: NotRequired[
        "capo_chime.types.alexa_for_business_metadata.AlexaForBusinessMetadata"
    ]
    """<p>The Alexa for Business metadata.</p>"""
    personal_pin: NotRequired["capo_chime.types.string.String"]
    """<p>The user's personal meeting PIN.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> User:
    out: User = {}  # type: ignore[typeddict-item]
    if data.get("UserId") is not None:
        out["user_id"] = data["UserId"]
    else:
        out["user_id"] = ""
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("PrimaryEmail") is not None:
        out["primary_email"] = data["PrimaryEmail"]
    if data.get("PrimaryProvisionedNumber") is not None:
        out["primary_provisioned_number"] = data["PrimaryProvisionedNumber"]
    if data.get("DisplayName") is not None:
        out["display_name"] = data["DisplayName"]
    if data.get("LicenseType") is not None:
        import capo_chime.types.license

        out["license_type"] = capo_chime.types.license._deserialize_json(
            data["LicenseType"]
        )
    if data.get("UserType") is not None:
        import capo_chime.types.user_type

        out["user_type"] = capo_chime.types.user_type._deserialize_json(
            data["UserType"]
        )
    if data.get("UserRegistrationStatus") is not None:
        import capo_chime.types.registration_status

        out["user_registration_status"] = (
            capo_chime.types.registration_status._deserialize_json(
                data["UserRegistrationStatus"]
            )
        )
    if data.get("UserInvitationStatus") is not None:
        import capo_chime.types.invite_status

        out["user_invitation_status"] = (
            capo_chime.types.invite_status._deserialize_json(
                data["UserInvitationStatus"]
            )
        )
    if data.get("RegisteredOn") is not None:
        import capo_chime.types.iso8601_timestamp

        out["registered_on"] = capo_chime.types.iso8601_timestamp._deserialize_json(
            data["RegisteredOn"]
        )
    if data.get("InvitedOn") is not None:
        import capo_chime.types.iso8601_timestamp

        out["invited_on"] = capo_chime.types.iso8601_timestamp._deserialize_json(
            data["InvitedOn"]
        )
    if data.get("AlexaForBusinessMetadata") is not None:
        import capo_chime.types.alexa_for_business_metadata

        out["alexa_for_business_metadata"] = (
            capo_chime.types.alexa_for_business_metadata._deserialize_json(
                data["AlexaForBusinessMetadata"]
            )
        )
    if data.get("PersonalPIN") is not None:
        out["personal_pin"] = data["PersonalPIN"]
    return out


def _redact_sensitive(value: User) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "primary_email" in value:
        out["primary_email"] = "*** Sensitive Data Redacted ***"
    if "primary_provisioned_number" in value:
        out["primary_provisioned_number"] = "*** Sensitive Data Redacted ***"
    if "display_name" in value:
        out["display_name"] = "*** Sensitive Data Redacted ***"
    if "alexa_for_business_metadata" in value:
        import capo_chime.types.alexa_for_business_metadata

        out["alexa_for_business_metadata"] = (
            capo_chime.types.alexa_for_business_metadata._redact_sensitive(
                value["alexa_for_business_metadata"]
            )
        )
    return out
