"""Generated from Smithy shape ``com.amazonaws.cloudtrail#PutEventConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudtrail.types.aggregation_configurations
    import capo_cloudtrail.types.context_key_selectors
    import capo_cloudtrail.types.max_event_size
    import capo_cloudtrail.types.string


class PutEventConfigurationRequest(TypedDict, closed=True):
    trail_name: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The name of the trail for which you want to update event configuration settings.</p>"""
    event_data_store: NotRequired["capo_cloudtrail.types.string.String"]
    """<p>The Amazon Resource Name (ARN) or ID suffix of the ARN of the event data store for which event configuration settings are updated.</p>"""
    max_event_size: NotRequired["capo_cloudtrail.types.max_event_size.MaxEventSize"]
    """<p>The maximum allowed size for events to be stored in the specified event data store. If you are using context key selectors, MaxEventSize must be set to Large.</p>"""
    context_key_selectors: NotRequired[
        "capo_cloudtrail.types.context_key_selectors.ContextKeySelectors"
    ]
    """<p>A list of context key selectors that will be included to provide enriched event data.</p>"""
    aggregation_configurations: NotRequired[
        "capo_cloudtrail.types.aggregation_configurations.AggregationConfigurations"
    ]
    """<p>The list of aggregation configurations that you want to configure for the trail.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: PutEventConfigurationRequest) -> dict:
    out: dict = {}
    if "trail_name" in value:
        out["TrailName"] = value["trail_name"]
    if "event_data_store" in value:
        out["EventDataStore"] = value["event_data_store"]
    if "max_event_size" in value:
        import capo_cloudtrail.types.max_event_size

        out["MaxEventSize"] = (
            capo_cloudtrail.types.max_event_size._serialize_aws_json_1_1(
                value["max_event_size"]
            )
        )
    if "context_key_selectors" in value:
        import capo_cloudtrail.types.context_key_selectors

        out["ContextKeySelectors"] = (
            capo_cloudtrail.types.context_key_selectors._serialize_aws_json_1_1(
                value["context_key_selectors"]
            )
        )
    if "aggregation_configurations" in value:
        import capo_cloudtrail.types.aggregation_configurations

        out["AggregationConfigurations"] = (
            capo_cloudtrail.types.aggregation_configurations._serialize_aws_json_1_1(
                value["aggregation_configurations"]
            )
        )
    return out
