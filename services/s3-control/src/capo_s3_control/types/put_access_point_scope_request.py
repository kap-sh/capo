"""Generated from Smithy shape ``com.amazonaws.s3control#PutAccessPointScopeRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_s3_control._protocol.xml import Element, SubElement

if TYPE_CHECKING:
    import capo_s3_control.types.access_point_name
    import capo_s3_control.types.account_id
    import capo_s3_control.types.scope


class PutAccessPointScopeRequest(TypedDict, closed=True):
    account_id: "capo_s3_control.types.account_id.AccountId"
    """<p> The Amazon Web Services account ID that owns the access point with scope that you want to create or replace. </p>"""
    name: "capo_s3_control.types.access_point_name.AccessPointName"
    """<p>The name of the access point with the scope that you want to create or replace.</p>"""
    scope: "capo_s3_control.types.scope.Scope"
    """<p>Object prefixes, API operations, or a combination of both.</p>"""


# --- restXml ser/de ---
def _serialize_xml(
    value: PutAccessPointScopeRequest, parent: Element, tag: str
) -> None:
    el = SubElement(parent, tag)
    import capo_s3_control.types.scope

    capo_s3_control.types.scope._serialize_xml(value["scope"], el, "Scope")
