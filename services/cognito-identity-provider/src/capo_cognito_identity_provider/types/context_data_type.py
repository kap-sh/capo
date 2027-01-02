"""Generated from Smithy shape ``com.amazonaws.cognitoidentityprovider#ContextDataType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cognito_identity_provider.types.http_header_list
    import capo_cognito_identity_provider.types.string_type


class ContextDataType(TypedDict, closed=True):
    ip_address: "capo_cognito_identity_provider.types.string_type.StringType"
    """<p>The source IP address of your user's device.</p>"""
    server_name: "capo_cognito_identity_provider.types.string_type.StringType"
    """<p>The name of your application's service endpoint.</p>"""
    server_path: "capo_cognito_identity_provider.types.string_type.StringType"
    """<p>The path of your application's service endpoint.</p>"""
    http_headers: "capo_cognito_identity_provider.types.http_header_list.HttpHeaderList"
    """<p>The HTTP headers from your user's authentication request.</p>"""
    encoded_data: NotRequired[
        "capo_cognito_identity_provider.types.string_type.StringType"
    ]
    """<p>Encoded device-fingerprint details that your app collected with the Amazon Cognito context data collection library. For more information, see <a href="https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pool-settings-adaptive-authentication.html#user-pool-settings-adaptive-authentication-device-fingerprint">Adding user device and session data to API requests</a>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContextDataType) -> dict:
    out: dict = {}
    out["IpAddress"] = value["ip_address"]
    out["ServerName"] = value["server_name"]
    out["ServerPath"] = value["server_path"]
    import capo_cognito_identity_provider.types.http_header_list

    out["HttpHeaders"] = (
        capo_cognito_identity_provider.types.http_header_list._serialize_aws_json_1_1(
            value["http_headers"]
        )
    )
    if "encoded_data" in value:
        out["EncodedData"] = value["encoded_data"]
    return out
