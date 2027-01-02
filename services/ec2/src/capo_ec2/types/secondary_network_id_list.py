"""Generated from Smithy shape ``com.amazonaws.ec2#SecondaryNetworkIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.secondary_network_id

SecondaryNetworkIdList: TypeAlias = list[
    "capo_ec2.types.secondary_network_id.SecondaryNetworkId"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: SecondaryNetworkIdList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
