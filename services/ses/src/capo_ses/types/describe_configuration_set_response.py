"""Generated from Smithy shape ``com.amazonaws.ses#DescribeConfigurationSetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ses._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ses.types.configuration_set
    import capo_ses.types.delivery_options
    import capo_ses.types.event_destinations
    import capo_ses.types.reputation_options
    import capo_ses.types.tracking_options


class DescribeConfigurationSetResponse(TypedDict, closed=True):
    configuration_set: NotRequired["capo_ses.types.configuration_set.ConfigurationSet"]
    """<p>The configuration set object associated with the specified configuration set.</p>"""
    event_destinations: NotRequired[
        "capo_ses.types.event_destinations.EventDestinations"
    ]
    """<p>A list of event destinations associated with the configuration set. </p>"""
    tracking_options: NotRequired["capo_ses.types.tracking_options.TrackingOptions"]
    """<p>The name of the custom open and click tracking domain associated with the configuration set.</p>"""
    delivery_options: NotRequired["capo_ses.types.delivery_options.DeliveryOptions"]
    reputation_options: NotRequired[
        "capo_ses.types.reputation_options.ReputationOptions"
    ]
    """<p>An object that represents the reputation settings for the configuration set. </p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeConfigurationSetResponse:
    out: DescribeConfigurationSetResponse = {}  # type: ignore[typeddict-item]
    child_configuration_set = el.find("ConfigurationSet")
    if child_configuration_set is not None:
        import capo_ses.types.configuration_set

        out["configuration_set"] = capo_ses.types.configuration_set._deserialize_query(
            child_configuration_set
        )
    child_event_destinations = el.find("EventDestinations")
    if child_event_destinations is not None:
        import capo_ses.types.event_destinations

        out["event_destinations"] = (
            capo_ses.types.event_destinations._deserialize_query(
                child_event_destinations
            )
        )
    child_tracking_options = el.find("TrackingOptions")
    if child_tracking_options is not None:
        import capo_ses.types.tracking_options

        out["tracking_options"] = capo_ses.types.tracking_options._deserialize_query(
            child_tracking_options
        )
    child_delivery_options = el.find("DeliveryOptions")
    if child_delivery_options is not None:
        import capo_ses.types.delivery_options

        out["delivery_options"] = capo_ses.types.delivery_options._deserialize_query(
            child_delivery_options
        )
    child_reputation_options = el.find("ReputationOptions")
    if child_reputation_options is not None:
        import capo_ses.types.reputation_options

        out["reputation_options"] = (
            capo_ses.types.reputation_options._deserialize_query(
                child_reputation_options
            )
        )
    return out
