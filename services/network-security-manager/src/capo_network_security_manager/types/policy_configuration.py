"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#PolicyConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.igw_firewall_config
    import capo_network_security_manager.types.remediation_enabled
    import capo_network_security_manager.types.resources_clean_up
    import capo_network_security_manager.types.waf_config


class PolicyConfiguration(TypedDict, closed=True):
    remediation_enabled: (
        "capo_network_security_manager.types.remediation_enabled.RemediationEnabled"
    )
    """<p>Specifies whether AWS Network Security Manager automatically remediates noncompliant resources. Default: <code>false</code>.</p>"""
    resources_clean_up: (
        "capo_network_security_manager.types.resources_clean_up.ResourcesCleanUp"
    )
    """<p>Specifies whether AWS Network Security Manager automatically removes the resources it created when they are no longer needed. This member is required, and the only supported value is <code>true</code>.</p>"""
    waf_config: NotRequired["capo_network_security_manager.types.waf_config.WafConfig"]
    """<p>AWS WAF-specific policy settings. This is populated only for AWS WAF policies.</p>"""
    igw_firewall_config: NotRequired[
        "capo_network_security_manager.types.igw_firewall_config.IgwFirewallConfig"
    ]
    """<p>Policy settings for Network Firewall automated internet firewall policies. Specify these settings only for this policy type.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyConfiguration) -> dict:
    out: dict = {}
    out["remediationEnabled"] = value.get("remediation_enabled", False)
    out["resourcesCleanUp"] = value.get("resources_clean_up", False)
    if "waf_config" in value:
        import capo_network_security_manager.types.waf_config

        out["wafConfig"] = (
            capo_network_security_manager.types.waf_config._serialize_json(
                value["waf_config"]
            )
        )
    if "igw_firewall_config" in value:
        import capo_network_security_manager.types.igw_firewall_config

        out["igwFirewallConfig"] = (
            capo_network_security_manager.types.igw_firewall_config._serialize_json(
                value["igw_firewall_config"]
            )
        )
    return out


def _deserialize_json(data: dict) -> PolicyConfiguration:
    out: PolicyConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("remediationEnabled") is not None:
        out["remediation_enabled"] = data["remediationEnabled"]
    else:
        out["remediation_enabled"] = False
    if data.get("resourcesCleanUp") is not None:
        out["resources_clean_up"] = data["resourcesCleanUp"]
    else:
        out["resources_clean_up"] = False
    if data.get("wafConfig") is not None:
        import capo_network_security_manager.types.waf_config

        out["waf_config"] = (
            capo_network_security_manager.types.waf_config._deserialize_json(
                data["wafConfig"]
            )
        )
    if data.get("igwFirewallConfig") is not None:
        import capo_network_security_manager.types.igw_firewall_config

        out["igw_firewall_config"] = (
            capo_network_security_manager.types.igw_firewall_config._deserialize_json(
                data["igwFirewallConfig"]
            )
        )
    return out
