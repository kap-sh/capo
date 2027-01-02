"""Generated from Smithy shape ``com.amazonaws.securityhub#RegisterConnectorV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class RegisterConnectorV2Request(TypedDict, closed=True):
    auth_code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The authCode retrieved from authUrl to complete the OAuth 2.0 authorization code flow.</p>"""
    auth_state: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The authState retrieved from authUrl to complete the OAuth 2.0 authorization code flow.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RegisterConnectorV2Request) -> dict:
    out: dict = {}
    if "auth_code" in value:
        out["AuthCode"] = value["auth_code"]
    if "auth_state" in value:
        out["AuthState"] = value["auth_state"]
    return out
