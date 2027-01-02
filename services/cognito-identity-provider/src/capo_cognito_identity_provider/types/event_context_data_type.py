"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#EventContextDataType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.string_type


class EventContextDataType(TypedDict, closed=True):
    ip_address: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The source IP address of your user's device.</p>"""
    device_name: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>The user's device name.</p>"""
    timezone: NotRequired["capo_cognito_identity_provider.types.string_type.StringType"]
    """<p>The user's time zone.</p>"""
    city: NotRequired["capo_cognito_identity_provider.types.string_type.StringType"]
    """<p>The user's city.</p>"""
    country: NotRequired["capo_cognito_identity_provider.types.string_type.StringType"]
    """<p>The user's country.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> EventContextDataType:
    out: EventContextDataType = {}  # type: ignore[typeddict-item]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("DeviceName") is not None:
        out["device_name"] = data["DeviceName"]
    if data.get("Timezone") is not None:
        out["timezone"] = data["Timezone"]
    if data.get("City") is not None:
        out["city"] = data["City"]
    if data.get("Country") is not None:
        out["country"] = data["Country"]
    return out
