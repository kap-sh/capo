"""Generated from Smithy shape ``com.amazonaws.ec2#DhcpOptionsIdStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.dhcp_options_id

DhcpOptionsIdStringList: TypeAlias = list[
    "capo_ec2.types.dhcp_options_id.DhcpOptionsId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DhcpOptionsIdStringList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
