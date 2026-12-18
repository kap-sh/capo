"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetDomainConnectUrlRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.custom_domain_name
    import capo_amplifygen3.types.domain_connect_callback_url


class GetDomainConnectUrlRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The domain name.</p>"""
    callback_url: NotRequired[
        "capo_amplifygen3.types.domain_connect_callback_url.DomainConnectCallbackUrl"
    ]
    """<p>The URL to return to after the registrar setup completes.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDomainConnectUrlRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDomainConnectUrlRequest:
    out: GetDomainConnectUrlRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("CallbackUrl") is not None:
        out["callback_url"] = data["CallbackUrl"]
    return out
