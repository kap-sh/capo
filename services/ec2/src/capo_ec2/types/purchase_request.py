"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer
    import capo_ec2.types.string


class PurchaseRequest(TypedDict, closed=True):
    instance_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of instances.</p>"""
    purchase_token: NotRequired["capo_ec2.types.string.String"]
    """<p>The purchase token.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: PurchaseRequest, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_count" in value:
        pairs.append((f"{key_prefix}InstanceCount", str(value["instance_count"])))
    if "purchase_token" in value:
        pairs.append((f"{key_prefix}PurchaseToken", str(value["purchase_token"])))
