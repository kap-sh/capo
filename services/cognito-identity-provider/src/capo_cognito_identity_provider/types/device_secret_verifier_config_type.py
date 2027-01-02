"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#DeviceSecretVerifierConfigType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type


class DeviceSecretVerifierConfigType(TypedDict, closed=True):
    password_verifier: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>A password verifier for a user's device. Used in SRP authentication.</p>"""
    salt: NotRequired["capo_cognito_identity_provider.types.string_type.StringType"]
    """<p>The salt that you want to use in SRP authentication with the user's device.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DeviceSecretVerifierConfigType) -> dict:
    out: dict = {}
    if "password_verifier" in value:
        out["PasswordVerifier"] = value["password_verifier"]
    if "salt" in value:
        out["Salt"] = value["salt"]
    return out
