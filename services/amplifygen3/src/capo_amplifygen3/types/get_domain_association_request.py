"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.custom_domain_name


class GetDomainAssociationRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The fully qualified domain name.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetDomainAssociationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetDomainAssociationRequest:
    out: GetDomainAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    return out
