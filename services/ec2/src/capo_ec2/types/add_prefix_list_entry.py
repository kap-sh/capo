"""Generated from Smithy shape ``com.amazonaws.ec2#AddPrefixListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class AddPrefixListEntry(TypedDict, closed=True):
    cidr: NotRequired["capo_ec2.types.string.String"]
    """<p>The CIDR block.</p>"""
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description for the entry.</p> <p>Constraints: Up to 255 characters in length.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AddPrefixListEntry, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "cidr" in value:
        pairs.append((f"{key_prefix}Cidr", str(value["cidr"])))
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
