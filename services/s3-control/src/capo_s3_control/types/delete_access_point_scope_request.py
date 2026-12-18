"""Generated from Smithy shape ``com.amazonaws.s3control#DeleteAccessPointScopeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.access_point_name
    import capo_s3_control.types.account_id


class DeleteAccessPointScopeRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p> The Amazon Web Services account ID that owns the access point with the scope that you want to delete. </p>"""
    name: "capo_s3_control.types.access_point_name.AccessPointName"
    """<p> The name of the access point with the scope that you want to delete. </p>"""


# --- restXml ser/de ---
def serialize_xml(
    value: DeleteAccessPointScopeRequest, parent: Element, tag: str
) -> None:
    SubElement(parent, tag)


def deserialize_xml(el: Element) -> DeleteAccessPointScopeRequest:
    out: DeleteAccessPointScopeRequest = {}  # type: ignore[typeddict-item]
    child_name = el.find("Name")
    if child_name is not None:
        out["name"] = str(child_name.text or "")
    else:
        out["name"] = ""
    return out
