"""Generated from Smithy shape ``com.amazonaws.elasticsearchservice#DeploymentStrategyOptionsStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_elasticsearch_service.errors import DeserializationError

if TYPE_CHECKING:
    import capo_elasticsearch_service.types.deployment_strategy_options
    import capo_elasticsearch_service.types.option_status


class DeploymentStrategyOptionsStatus(TypedDict, closed=True):
    options: "capo_elasticsearch_service.types.deployment_strategy_options.DeploymentStrategyOptions"
    """<p>Specifies deployment strategy options for the specified Elasticsearch domain.</p>"""
    status: "capo_elasticsearch_service.types.option_status.OptionStatus"
    """<p>Specifies the status of the deployment strategy options for the specified Elasticsearch domain.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DeploymentStrategyOptionsStatus:
    out: DeploymentStrategyOptionsStatus = {}  # type: ignore[typeddict-item]
    if data.get("Options") is not None:
        import capo_elasticsearch_service.types.deployment_strategy_options

        out["options"] = (
            capo_elasticsearch_service.types.deployment_strategy_options._deserialize_json(
                data["Options"]
            )
        )
    else:
        raise DeserializationError("DeploymentStrategyOptionsStatus.options required")
    if data.get("Status") is not None:
        import capo_elasticsearch_service.types.option_status

        out["status"] = (
            capo_elasticsearch_service.types.option_status._deserialize_json(
                data["Status"]
            )
        )
    else:
        raise DeserializationError("DeploymentStrategyOptionsStatus.status required")
    return out
