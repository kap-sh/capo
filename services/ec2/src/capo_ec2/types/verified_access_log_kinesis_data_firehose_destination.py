"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogKinesisDataFirehoseDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_log_delivery_status


class VerifiedAccessLogKinesisDataFirehoseDestination(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether logging is enabled.</p>"""
    delivery_status: NotRequired[
        "capo_ec2.types.verified_access_log_delivery_status.VerifiedAccessLogDeliveryStatus"
    ]
    """<p>The delivery status.</p>"""
    delivery_stream: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the delivery stream.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(
    el: Element,
) -> VerifiedAccessLogKinesisDataFirehoseDestination:
    out: VerifiedAccessLogKinesisDataFirehoseDestination = {}  # type: ignore[typeddict-item]
    child_enabled = el.find("enabled")
    if child_enabled is not None:
        out["enabled"] = (child_enabled.text or "").lower() == "true"
    child_delivery_status = el.find("deliveryStatus")
    if child_delivery_status is not None:
        import capo_ec2.types.verified_access_log_delivery_status

        out["delivery_status"] = (
            capo_ec2.types.verified_access_log_delivery_status._deserialize_ec2_query(
                child_delivery_status
            )
        )
    child_delivery_stream = el.find("deliveryStream")
    if child_delivery_stream is not None:
        out["delivery_stream"] = str(child_delivery_stream.text or "")
    return out
