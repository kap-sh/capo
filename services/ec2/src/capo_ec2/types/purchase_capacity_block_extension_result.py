"""Generated from Smithy shape ``com.amazonaws.ec2#PurchaseCapacityBlockExtensionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.capacity_block_extension_set


class PurchaseCapacityBlockExtensionResult(TypedDict, closed=True):
    capacity_block_extensions: NotRequired[
        "capo_ec2.types.capacity_block_extension_set.CapacityBlockExtensionSet"
    ]
    """<p>The purchased Capacity Block extensions. </p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PurchaseCapacityBlockExtensionResult:
    out: PurchaseCapacityBlockExtensionResult = {}  # type: ignore[typeddict-item]
    child_capacity_block_extensions = el.find("capacityBlockExtensionSet")
    if child_capacity_block_extensions is not None:
        import capo_ec2.types.capacity_block_extension_set

        out["capacity_block_extensions"] = (
            capo_ec2.types.capacity_block_extension_set._deserialize_ec2_query(
                child_capacity_block_extensions
            )
        )
    return out
