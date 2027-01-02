"""Generated from Smithy shape ``com.amazonaws.ec2#KeyPairIdStringList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.key_pair_id

KeyPairIdStringList: TypeAlias = list["capo_ec2.types.key_pair_id.KeyPairId"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: KeyPairIdStringList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))
