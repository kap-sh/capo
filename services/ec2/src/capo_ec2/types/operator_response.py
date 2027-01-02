"""Generated from Smithy shape ``com.amazonaws.ec2#OperatorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class OperatorResponse(TypedDict, closed=True):
    managed: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If <code>true</code>, the resource is managed by a service provider.</p>"""
    principal: NotRequired["capo_ec2.types.string.String"]
    """<p>If <code>managed</code> is <code>true</code>, then the principal is returned. The principal is the service provider that manages the resource.</p>"""
    hidden_by_default: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>If <code>true</code>, the resource is hidden by default based on the managed resource visibility settings for the account.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> OperatorResponse:
    out: OperatorResponse = {}  # type: ignore[typeddict-item]
    child_managed = el.find("managed")
    if child_managed is not None:
        out["managed"] = (child_managed.text or "").lower() == "true"
    child_principal = el.find("principal")
    if child_principal is not None:
        out["principal"] = str(child_principal.text or "")
    child_hidden_by_default = el.find("hiddenByDefault")
    if child_hidden_by_default is not None:
        out["hidden_by_default"] = (
            child_hidden_by_default.text or ""
        ).lower() == "true"
    return out
