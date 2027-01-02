"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#SMSMfaSettingsType``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.boolean_type


class SMSMfaSettingsType(TypedDict, closed=True):
    enabled: "capo_cognito_identity_provider.types.boolean_type.BooleanType"
    """<p>Specifies whether SMS message MFA is activated. If an MFA type is activated for a user, the user will be prompted for MFA during all sign-in attempts, unless device tracking is turned on and the device has been trusted.</p>"""
    preferred_mfa: "capo_cognito_identity_provider.types.boolean_type.BooleanType"
    """<p>Specifies whether SMS is the preferred MFA method. If true, your user pool prompts the specified user for a code delivered by SMS message after username-password sign-in succeeds. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SMSMfaSettingsType) -> dict:
    out: dict = {}
    out["Enabled"] = value.get("enabled", False)
    out["PreferredMfa"] = value.get("preferred_mfa", False)
    return out
