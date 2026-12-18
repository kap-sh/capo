"""Generated from Smithy shape ``com.amazonaws.amplifygen3#UpdateDomainAssociationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.app_name
    import capo_amplifygen3.types.custom_domain_name
    import capo_amplifygen3.types.routing


class UpdateDomainAssociationRequest(TypedDict, closed=True):
    app_name: "capo_amplifygen3.types.app_name.AppName"
    """<p>The name of the app.</p>"""
    domain_name: "capo_amplifygen3.types.custom_domain_name.CustomDomainName"
    """<p>The fully qualified domain name.</p>"""
    routing: NotRequired["capo_amplifygen3.types.routing.Routing"]
    """<p>The routing configuration for the domain.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateDomainAssociationRequest) -> dict:
    out: dict = {}
    if "routing" in value:
        import capo_amplifygen3.types.routing

        out["Routing"] = capo_amplifygen3.types.routing.serialize_json(value["routing"])
    return out


def deserialize_json(data: dict) -> UpdateDomainAssociationRequest:
    out: UpdateDomainAssociationRequest = {}  # type: ignore[typeddict-item]
    if data.get("AppName") is not None:
        out["app_name"] = data["AppName"]
    else:
        out["app_name"] = ""
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("Routing") is not None:
        import capo_amplifygen3.types.routing

        out["routing"] = capo_amplifygen3.types.routing.deserialize_json(
            data["Routing"]
        )
    return out
