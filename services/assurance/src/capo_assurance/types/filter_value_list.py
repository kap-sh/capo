"""Generated from Smithy shape ``com.amazonaws.assurance#FilterValueList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.filter_value

FilterValueList: TypeAlias = list["capo_assurance.types.filter_value.FilterValue"]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: FilterValueList) -> list:
    return list(value)
