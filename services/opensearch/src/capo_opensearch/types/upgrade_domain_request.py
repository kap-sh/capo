"""Generated from Smithy shape ``com.amazonaws.opensearch#UpgradeDomainRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.advanced_options
    import capo_opensearch.types.boolean
    import capo_opensearch.types.deployment_strategy_override_options
    import capo_opensearch.types.domain_name
    import capo_opensearch.types.version_string


class UpgradeDomainRequest(TypedDict, closed=True):
    domain_name: "capo_opensearch.types.domain_name.DomainName"
    """<p>Name of the OpenSearch Service domain that you want to upgrade.</p>"""
    target_version: "capo_opensearch.types.version_string.VersionString"
    """<p>OpenSearch or Elasticsearch version to which you want to upgrade, in the format Opensearch_X.Y or Elasticsearch_X.Y.</p>"""
    perform_check_only: NotRequired["capo_opensearch.types.boolean.Boolean"]
    """<p>When true, indicates that an upgrade eligibility check needs to be performed. Does not actually perform the upgrade.</p>"""
    advanced_options: NotRequired[
        "capo_opensearch.types.advanced_options.AdvancedOptions"
    ]
    """<p>Only supports the <code>override_main_response_version</code> parameter and not other advanced options. You can only include this option when upgrading to an OpenSearch version. Specifies whether the domain reports its version as 7.10 so that it continues to work with Elasticsearch OSS clients and plugins.</p>"""
    deployment_strategy_options: NotRequired[
        "capo_opensearch.types.deployment_strategy_override_options.DeploymentStrategyOverrideOptions"
    ]
    """<p>Overrides the deployment strategy for this upgrade. To run a cloned blue/green upgrade, set <code>DeploymentStrategy</code> to <code>ClonedBlueGreen</code>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpgradeDomainRequest) -> dict:
    out: dict = {}
    out["DomainName"] = value["domain_name"]
    out["TargetVersion"] = value["target_version"]
    if "perform_check_only" in value:
        out["PerformCheckOnly"] = value["perform_check_only"]
    if "advanced_options" in value:
        import capo_opensearch.types.advanced_options

        out["AdvancedOptions"] = capo_opensearch.types.advanced_options._serialize_json(
            value["advanced_options"]
        )
    if "deployment_strategy_options" in value:
        import capo_opensearch.types.deployment_strategy_override_options

        out["DeploymentStrategyOptions"] = (
            capo_opensearch.types.deployment_strategy_override_options._serialize_json(
                value["deployment_strategy_options"]
            )
        )
    return out
