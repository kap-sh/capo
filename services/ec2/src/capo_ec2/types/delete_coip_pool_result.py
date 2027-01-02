"""Generated from Smithy shape ``com.amazonaws.ec2#DeleteCoipPoolResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.coip_pool


class DeleteCoipPoolResult(TypedDict, closed=True):
    coip_pool: NotRequired["capo_ec2.types.coip_pool.CoipPool"]
    """<p>Information about the CoIP address pool.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DeleteCoipPoolResult:
    out: DeleteCoipPoolResult = {}  # type: ignore[typeddict-item]
    child_coip_pool = el.find("coipPool")
    if child_coip_pool is not None:
        import capo_ec2.types.coip_pool

        out["coip_pool"] = capo_ec2.types.coip_pool._deserialize_ec2_query(
            child_coip_pool
        )
    return out
