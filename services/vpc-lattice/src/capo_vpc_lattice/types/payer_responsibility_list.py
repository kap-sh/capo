"""Generated from Smithy shape ``com.amazonaws.vpclattice#PayerResponsibilityList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_vpc_lattice.types.payer_responsibility_entry

PayerResponsibilityList: TypeAlias = list[
    "capo_vpc_lattice.types.payer_responsibility_entry.PayerResponsibilityEntry"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PayerResponsibilityList:
    import capo_vpc_lattice.types.payer_responsibility_entry

    out: PayerResponsibilityList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_vpc_lattice.types.payer_responsibility_entry._deserialize_json(item)
        )
    return out
