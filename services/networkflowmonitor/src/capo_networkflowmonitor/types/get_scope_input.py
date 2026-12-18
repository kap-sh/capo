"""Generated from Smithy shape ``com.amazonaws.networkflowmonitor#GetScopeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_networkflowmonitor.types.scope_id


class GetScopeInput(TypedDict, closed=True):
    scope_id: "capo_networkflowmonitor.types.scope_id.ScopeId"
    """<p>The identifier for the scope that includes the resources you want to get data results for. A scope ID is an internally-generated identifier that includes all the resources for a specific root account. A scope ID is returned from a <code>CreateScope</code> API call.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetScopeInput) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetScopeInput:
    out: GetScopeInput = {}  # type: ignore[typeddict-item]
    if data.get("scopeId") is not None:
        out["scope_id"] = data["scopeId"]
    else:
        out["scope_id"] = ""
    return out
