"""Generated from Smithy shape ``com.amazonaws.opensearch#UpgradeDomainResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.advanced_options
    import capo_opensearch.types.boolean
    import capo_opensearch.types.change_progress_details
    import capo_opensearch.types.deployment_strategy_override_options
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.string
    import capo_opensearch.types.version_string


class UpgradeDomainResponse(TypedDict, closed=True):
    upgrade_id: NotRequired["capo_opensearch.types.string.String"]
    """<p>The unique identifier of the domain upgrade.</p>"""
    domain_name: NotRequired["capo_opensearch.types.domain_name.DomainName"]
    """<p>The name of the domain that was upgraded.</p>"""
    target_version: NotRequired["capo_opensearch.types.version_string.VersionString"]
    """<p>OpenSearch or Elasticsearch version that the domain was upgraded to.</p>"""
    perform_check_only: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>When true, indicates that an upgrade eligibility check was performed.</p>"""
    advanced_options: NotRequired[
        "capo_opensearch.types.advanced_options.AdvancedOptions"
    ]
    """<p>The advanced options configuration for the domain.</p>"""
    deployment_strategy_options: NotRequired[
        "capo_opensearch.types.deployment_strategy_override_options.DeploymentStrategyOverrideOptions"
    ]
    """<p>The deployment strategy override used for the upgrade.</p>"""
    change_progress_details: NotRequired[
        "capo_opensearch.types.change_progress_details.ChangeProgressDetails"
    ]
    """<p>Container for information about a configuration change happening on a domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpgradeDomainResponse:
    out: UpgradeDomainResponse = {}  # type: ignore[typeddict-item]
    if data.get("UpgradeId") is not None:
        out["upgrade_id"] = data["UpgradeId"]
    if data.get("DomainName") is not None:
        out["domain_name"] = data["DomainName"]
    if data.get("TargetVersion") is not None:
        out["target_version"] = data["TargetVersion"]
    if data.get("PerformCheckOnly") is not None:
        out["perform_check_only"] = data["PerformCheckOnly"]
    if data.get("AdvancedOptions") is not None:
        import capo_opensearch.types.advanced_options

        out["advanced_options"] = (
            capo_opensearch.types.advanced_options._deserialize_json(
                data["AdvancedOptions"]
            )
        )
    if data.get("DeploymentStrategyOptions") is not None:
        import capo_opensearch.types.deployment_strategy_override_options

        out["deployment_strategy_options"] = (
            capo_opensearch.types.deployment_strategy_override_options._deserialize_json(
                data["DeploymentStrategyOptions"]
            )
        )
    if data.get("ChangeProgressDetails") is not None:
        import capo_opensearch.types.change_progress_details

        out["change_progress_details"] = (
            capo_opensearch.types.change_progress_details._deserialize_json(
                data["ChangeProgressDetails"]
            )
        )
    return out
