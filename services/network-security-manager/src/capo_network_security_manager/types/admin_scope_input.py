"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#AdminScopeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.admin_firewall_type_scope
    import capo_network_security_manager.types.admin_scope_filter_input


class AdminScopeInput(TypedDict, closed=True):
    scope_filter: NotRequired[
        "capo_network_security_manager.types.admin_scope_filter_input.AdminScopeFilterInput"
    ]
    """<p>The filter that determines which accounts and organizational units are in the administrator's scope.</p>"""
    firewall_type_scope: NotRequired[
        "capo_network_security_manager.types.admin_firewall_type_scope.AdminFirewallTypeScope"
    ]
    """<p>The firewall types that the administrator can create and manage.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AdminScopeInput) -> dict:
    out: dict = {}
    if "scope_filter" in value:
        import capo_network_security_manager.types.admin_scope_filter_input

        out["scopeFilter"] = (
            capo_network_security_manager.types.admin_scope_filter_input._serialize_json(
                value["scope_filter"]
            )
        )
    if "firewall_type_scope" in value:
        import capo_network_security_manager.types.admin_firewall_type_scope

        out["firewallTypeScope"] = (
            capo_network_security_manager.types.admin_firewall_type_scope._serialize_json(
                value["firewall_type_scope"]
            )
        )
    return out
