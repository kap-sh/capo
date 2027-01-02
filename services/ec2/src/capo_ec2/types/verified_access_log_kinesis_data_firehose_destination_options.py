"""Generated from Smithy shape ``com.amazonaws.ec2#VerifiedAccessLogKinesisDataFirehoseDestinationOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.boolean
    import capo_ec2.types.string


class VerifiedAccessLogKinesisDataFirehoseDestinationOptions(TypedDict, closed=True):
    enabled: NotRequired["capo_ec2.types.boolean.Boolean"]
    """<p>Indicates whether logging is enabled.</p>"""
    delivery_stream: NotRequired["capo_ec2.types.string.String"]
    """<p>The ID of the delivery stream.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VerifiedAccessLogKinesisDataFirehoseDestinationOptions,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "enabled" in value:
        pairs.append((f"{key_prefix}Enabled", "true" if value["enabled"] else "false"))
    if "delivery_stream" in value:
        pairs.append((f"{key_prefix}DeliveryStream", str(value["delivery_stream"])))
