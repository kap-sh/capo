"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ConfirmDeviceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.device_key_type
    import capo_cognito_identity_provider.types.device_name_type
    import capo_cognito_identity_provider.types.device_secret_verifier_config_type
    import capo_cognito_identity_provider.types.token_model_type


class ConfirmDeviceRequest(TypedDict, closed=True):
    access_token: "capo_cognito_identity_provider.types.token_model_type.TokenModelType"
    """<p>A valid access token that Amazon Cognito issued to the currently signed-in user. Must include a scope claim for <code>aws.cognito.signin.user.admin</code>.</p>"""
    device_key: "capo_cognito_identity_provider.types.device_key_type.DeviceKeyType"
    """<p>The unique identifier, or device key, of the device that you want to update the status for.</p>"""
    device_secret_verifier_config: NotRequired[
        "capo_cognito_identity_provider.types.device_secret_verifier_config_type.DeviceSecretVerifierConfigType"
    ]
    """<p>The configuration of the device secret verifier.</p>"""
    device_name: NotRequired[
        "capo_cognito_identity_provider.types.device_name_type.DeviceNameType"
    ]
    """<p>A friendly name for the device, for example <code>MyMobilePhone</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfirmDeviceRequest) -> dict:
    out: dict = {}
    out["AccessToken"] = value["access_token"]
    out["DeviceKey"] = value["device_key"]
    if "device_secret_verifier_config" in value:
        import capo_cognito_identity_provider.types.device_secret_verifier_config_type

        out["DeviceSecretVerifierConfig"] = (
            capo_cognito_identity_provider.types.device_secret_verifier_config_type._serialize_aws_json_1_1(
                value["device_secret_verifier_config"]
            )
        )
    if "device_name" in value:
        out["DeviceName"] = value["device_name"]
    return out


def _redact_sensitive(value: ConfirmDeviceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "access_token" in value:
        out["access_token"] = "*** Sensitive Data Redacted ***"
    return out
