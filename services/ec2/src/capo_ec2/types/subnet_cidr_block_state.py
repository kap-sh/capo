"""Generated from Smithy shape ``com.amazonaws.ec2#SubnetCidrBlockState``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string
    import capo_ec2.types.subnet_cidr_block_state_code


class SubnetCidrBlockState(TypedDict, closed=True):
    state: NotRequired[
        "capo_ec2.types.subnet_cidr_block_state_code.SubnetCidrBlockStateCode"
    ]
    """<p>The state of a CIDR block.</p>"""
    status_message: NotRequired["capo_ec2.types.string.String"]
    """<p>A message about the status of the CIDR block, if applicable.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> SubnetCidrBlockState:
    out: SubnetCidrBlockState = {}  # type: ignore[typeddict-item]
    child_state = el.find("state")
    if child_state is not None:
        import capo_ec2.types.subnet_cidr_block_state_code

        out["state"] = (
            capo_ec2.types.subnet_cidr_block_state_code._deserialize_ec2_query(
                child_state
            )
        )
    child_status_message = el.find("statusMessage")
    if child_status_message is not None:
        out["status_message"] = str(child_status_message.text or "")
    return out
