"""Generated from Smithy shape ``com.amazonaws.customerprofiles#DeleteDomainLayoutRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_customer_profiles.types.name


class DeleteDomainLayoutRequest(TypedDict, closed=True):
    domain_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the domain.</p>"""
    layout_definition_name: "capo_customer_profiles.types.name.name"
    """<p>The unique name of the layout.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteDomainLayoutRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteDomainLayoutRequest:
    out: DeleteDomainLayoutRequest = {}  # type: ignore[typeddict-item]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    else:
        out["domain_name"] = ""
    if data.get("LayoutDefinitionName") is not None:
        out["layout_definition_name"] = data["LayoutDefinitionName"]
    else:
        out["layout_definition_name"] = ""
    return out
