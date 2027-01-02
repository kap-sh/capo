"""Generated from Smithy shape ``com.amazonaws.s3control#GetAccessPointScopeResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_s3_control._protocol.xml import Element

if TYPE_CHECKING:
    import capo_s3_control.types.scope


class GetAccessPointScopeResult(TypedDict, closed=True):
    scope: NotRequired["capo_s3_control.types.scope.Scope"]
    """<p>The contents of the access point scope.</p>"""


# --- restXml ser/de ---
def _deserialize_xml(el: Element) -> GetAccessPointScopeResult:
    out: GetAccessPointScopeResult = {}  # type: ignore[typeddict-item]
    child_scope = el.find("Scope")
    if child_scope is not None:
        import capo_s3_control.types.scope

        out["scope"] = capo_s3_control.types.scope._deserialize_xml(child_scope)
    return out
