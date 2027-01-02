"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogS3Destination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string
    import capo_ec2.types.verified_access_log_delivery_status


class VerifiedAccessLogS3Destination(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether logging is enabled.</p>"""
    delivery_status: NotRequired[
        "capo_ec2.types.verified_access_log_delivery_status.VerifiedAccessLogDeliveryStatus"
    ]
    """<p>The delivery status.</p>"""
    bucket_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The bucket name.</p>"""
    prefix: NotRequired["capo_ec2.types.string.String"]
    """<p>The bucket prefix.</p>"""
    bucket_owner: NotRequired["capo_ec2.types.string.String"]
    """<p>The Amazon Web Services account number that owns the bucket.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> VerifiedAccessLogS3Destination:
    out: VerifiedAccessLogS3Destination = {}  # type: ignore[typeddict-item]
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
    child_bucket_name = el.find("bucketName")
    if child_bucket_name is not None:
        out["bucket_name"] = str(child_bucket_name.text or "")
    child_prefix = el.find("prefix")
    if child_prefix is not None:
        out["prefix"] = str(child_prefix.text or "")
    child_bucket_owner = el.find("bucketOwner")
    if child_bucket_owner is not None:
        out["bucket_owner"] = str(child_bucket_owner.text or "")
    return out
