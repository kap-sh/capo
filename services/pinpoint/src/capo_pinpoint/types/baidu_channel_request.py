"""Generated from Smithy shape ``com.amazonaws.pinpoint#BaiduChannelRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_pinpoint.types.__boolean
    import capo_pinpoint.types.__string


class BaiduChannelRequest(TypedDict, closed=True):
    api_key: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The API key that you received from the Baidu Cloud Push service to communicate with the service.</p>"""
    enabled: NotRequired["capo_pinpoint.types.__boolean.__boolean"]
    """<p>Specifies whether to enable the Baidu channel for the application.</p>"""
    secret_key: NotRequired["capo_pinpoint.types.__string.__string"]
    """<p>The secret key that you received from the Baidu Cloud Push service to communicate with the service.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BaiduChannelRequest) -> dict:
    out: dict = {}
    if "api_key" in value:
        out["ApiKey"] = value["api_key"]
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    if "secret_key" in value:
        out["SecretKey"] = value["secret_key"]
    return out
