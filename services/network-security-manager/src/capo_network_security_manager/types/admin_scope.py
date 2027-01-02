"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#AdminScope``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.admin_firewall_type_scope
    import capo_network_security_manager.types.admin_scope_filter


class AdminScope(TypedDict, closed=True):
    scope_filter: NotRequired[
        "capo_network_security_manager.types.admin_scope_filter.AdminScopeFilter"
    ]
    """<p>The filter that determines which accounts and organizational units are in the administrator's scope.</p>"""
    firewall_type_scope: NotRequired[
        "capo_network_security_manager.types.admin_firewall_type_scope.AdminFirewallTypeScope"
    ]
    """<p>The firewall types that the administrator can create and manage.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AdminScope:
    out: AdminScope = {}  # type: ignore[typeddict-item]
    if data.get("scopeFilter") is not None:
        import capo_network_security_manager.types.admin_scope_filter

        out["scope_filter"] = (
            capo_network_security_manager.types.admin_scope_filter._deserialize_json(
                data["scopeFilter"]
            )
        )
    if data.get("firewallTypeScope") is not None:
        import capo_network_security_manager.types.admin_firewall_type_scope

        out["firewall_type_scope"] = (
            capo_network_security_manager.types.admin_firewall_type_scope._deserialize_json(
                data["firewallTypeScope"]
            )
        )
    return out


def _redact_sensitive(value: AdminScope) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "scope_filter" in value:
        import capo_network_security_manager.types.admin_scope_filter

        out["scope_filter"] = (
            capo_network_security_manager.types.admin_scope_filter._redact_sensitive(
                value["scope_filter"]
            )
        )
    return out
