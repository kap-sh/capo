"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ScopeReference``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.scope_identifier


class ScopeReference(TypedDict, closed=True):
    scope_identifier: (
        "capo_network_security_manager.types.scope_identifier.ScopeIdentifier"
    )
    """<p>The identifier of the scope. This is the scope's Amazon Resource Name (ARN).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ScopeReference) -> dict:
    out: dict = {}
    out["scopeIdentifier"] = value["scope_identifier"]
    return out
