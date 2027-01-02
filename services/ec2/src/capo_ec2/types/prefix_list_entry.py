"""Generated from Smithy shape ``com.amazonaws.ec2#PrefixListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.string


class PrefixListEntry(TypedDict, closed=True):
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The CIDR block.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>The description.</p>"""


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> PrefixListEntry:
    out: PrefixListEntry = {}  # type: ignore[typeddict-item]
    child_cidr = el.find("cidr")
    if child_cidr is not None:
        out["cidr"] = str(child_cidr.text or "")
    child_description = el.find("description")
    if child_description is not None:
        out["description"] = str(child_description.text or "")
    return out
