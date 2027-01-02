"""Generated from Smithy shape ``com.amazonaws.configservice#PutConfigurationAggregatorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.configuration_aggregator


class PutConfigurationAggregatorResponse(TypedDict, closed=True):
    configuration_aggregator: NotRequired[
        "capo_config_service.types.configuration_aggregator.ConfigurationAggregator"
    ]
    """<p>Returns a ConfigurationAggregator object.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutConfigurationAggregatorResponse:
    out: PutConfigurationAggregatorResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationAggregator") is not None:
        import capo_config_service.types.configuration_aggregator

        out["configuration_aggregator"] = (
            capo_config_service.types.configuration_aggregator._deserialize_aws_json_1_1(
                data["ConfigurationAggregator"]
            )
        )
    return out
