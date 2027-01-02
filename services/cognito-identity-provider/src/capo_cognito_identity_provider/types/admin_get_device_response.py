"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#AdminGetDeviceResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_cognito_identity_provider.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.device_type


class AdminGetDeviceResponse(TypedDict, closed=True):
    device: "capo_cognito_identity_provider.types.device_type.DeviceType"
    """<p>Details of the requested device. Includes device information, last-accessed and created dates, and the device key.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AdminGetDeviceResponse:
    out: AdminGetDeviceResponse = {}  # type: ignore[typeddict-item]
    if data.get("Device") is not None:
        import capo_cognito_identity_provider.types.device_type

        out["device"] = (
            capo_cognito_identity_provider.types.device_type._deserialize_aws_json_1_1(
                data["Device"]
            )
        )
    else:
        raise DeserializationError("AdminGetDeviceResponse.device required")
    return out


def _redact_sensitive(value: AdminGetDeviceResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "device" in value:
        import capo_cognito_identity_provider.types.device_type

        out["device"] = (
            capo_cognito_identity_provider.types.device_type._redact_sensitive(
                value["device"]
            )
        )
    return out
