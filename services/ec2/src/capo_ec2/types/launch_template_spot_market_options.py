"""Generated from Smithy shape ``com.amazonaws.ec2#LaunchTemplateSpotMarketOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.date_time
    import capo_ec2.types.instance_interruption_behavior
    import capo_ec2.types.integer
    import capo_ec2.types.spot_instance_type
    import capo_ec2.types.string


class LaunchTemplateSpotMarketOptions(TypedDict, closed=True):
    max_price: NotRequired["capo_ec2.types.string.String"]
    """<p>The maximum hourly price you're willing to pay for a Spot Instance. We do not recommend using this parameter because it can lead to increased interruptions. If you do not specify this parameter, you will pay the current Spot price. If you do specify this parameter, it must be more than USD $0.001. Specifying a value below USD $0.001 will result in an <code>InvalidParameterValue</code> error message when the launch template is used to launch an instance.</p>"""
    spot_instance_type: NotRequired[
        "capo_ec2.types.spot_instance_type.SpotInstanceType"
    ]
    """<p>The Spot Instance request type.</p>"""
    block_duration_minutes: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The required duration for the Spot Instances (also known as Spot blocks), in minutes. This value must be a multiple of 60 (60, 120, 180, 240, 300, or 360).</p>"""
    valid_until: NotRequired["capo_ec2.types.date_time.DateTime"]
    """<p>The end date of the request. For a one-time request, the request remains active until all instances launch, the request is canceled, or this date is reached. If the request is persistent, it remains active until it is canceled or this date and time is reached.</p>"""
    instance_interruption_behavior: NotRequired[
        "capo_ec2.types.instance_interruption_behavior.InstanceInterruptionBehavior"
    ]
    """<p>The behavior when a Spot Instance is interrupted.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> LaunchTemplateSpotMarketOptions:
    out: LaunchTemplateSpotMarketOptions = {}  # type: ignore[typeddict-item]
    child_max_price = el.find("maxPrice")
    if child_max_price is not None:
        out["max_price"] = str(child_max_price.text or "")
    child_spot_instance_type = el.find("spotInstanceType")
    if child_spot_instance_type is not None:
        import capo_ec2.types.spot_instance_type

        out["spot_instance_type"] = (
            capo_ec2.types.spot_instance_type._deserialize_ec2_query(
                child_spot_instance_type
            )
        )
    child_block_duration_minutes = el.find("blockDurationMinutes")
    if child_block_duration_minutes is not None:
        out["block_duration_minutes"] = int(child_block_duration_minutes.text or "")
    child_valid_until = el.find("validUntil")
    if child_valid_until is not None:
        import capo_ec2.types.date_time

        out["valid_until"] = capo_ec2.types.date_time._deserialize_ec2_query(
            child_valid_until
        )
    child_instance_interruption_behavior = el.find("instanceInterruptionBehavior")
    if child_instance_interruption_behavior is not None:
        import capo_ec2.types.instance_interruption_behavior

        out["instance_interruption_behavior"] = (
            capo_ec2.types.instance_interruption_behavior._deserialize_ec2_query(
                child_instance_interruption_behavior
            )
        )
    return out
