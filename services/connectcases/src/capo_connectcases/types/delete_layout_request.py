"""Generated from Smithy shape ``com.amazonaws.connectcases#DeleteLayoutRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.domain_id
    import capo_connectcases.types.identifier_type
    import capo_connectcases.types.layout_id


class DeleteLayoutRequest(TypedDict, closed=True):
    domain_id: "capo_connectcases.types.domain_id.DomainId"
    """<p>The unique identifier of the Cases domain.</p>"""
    layout_id: "capo_connectcases.types.layout_id.LayoutId"
    """<p>The unique identifier of the layout.</p>"""
    identifier_type: NotRequired[
        "capo_connectcases.types.identifier_type.IdentifierType"
    ]
    """<p>Specifies how to read <code>layoutId</code>. To identify the layout by its name, set this to <code>NAME</code>. The default is <code>ID</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeleteLayoutRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DeleteLayoutRequest:
    out: DeleteLayoutRequest = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    else:
        out["domain_id"] = ""
    if data.get("layoutId") is not None:
        out["layout_id"] = data["layoutId"]
    else:
        out["layout_id"] = ""
    if data.get("identifierType") is not None:
        out["identifier_type"] = data["identifierType"]
    return out
