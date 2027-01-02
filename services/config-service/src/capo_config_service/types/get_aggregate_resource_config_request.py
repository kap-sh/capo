"""Generated from Smithy shape ``com.amazonaws.configservice#GetAggregateResourceConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.aggregate_resource_identifier
    import capo_config_service.types.configuration_aggregator_name


class GetAggregateResourceConfigRequest(TypedDict, closed=True):
    configuration_aggregator_name: "capo_config_service.types.configuration_aggregator_name.ConfigurationAggregatorName"
    """<p>The name of the configuration aggregator.</p>"""
    resource_identifier: "capo_config_service.types.aggregate_resource_identifier.AggregateResourceIdentifier"
    """<p>An object that identifies aggregate resource.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAggregateResourceConfigRequest) -> dict:
    out: dict = {}
    out["ConfigurationAggregatorName"] = value["configuration_aggregator_name"]
    import capo_config_service.types.aggregate_resource_identifier

    out["ResourceIdentifier"] = (
        capo_config_service.types.aggregate_resource_identifier._serialize_aws_json_1_1(
            value["resource_identifier"]
        )
    )
    return out
