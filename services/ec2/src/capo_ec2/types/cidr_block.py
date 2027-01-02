"""Generated from Smithy shape ``com.amazonaws.ec2#CidrBlock``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class CidrBlock(TypedDict, closed=True):
    cidr_block: NotRequired["capo_ec2.types.string.String"]
    """<p>The IPv4 CIDR block.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> CidrBlock:
    out: CidrBlock = {}  # type: ignore[typeddict-item]
    child_cidr_block = el.find("cidrBlock")
    if child_cidr_block is not None:
        out["cidr_block"] = str(child_cidr_block.text or "")
    return out
