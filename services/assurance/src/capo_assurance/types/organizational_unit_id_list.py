"""Generated from Smithy shape ``com.amazonaws.assurance#OrganizationalUnitIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.organizational_unit_id

OrganizationalUnitIdList: TypeAlias = list[
    "capo_assurance.types.organizational_unit_id.OrganizationalUnitId"
]


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationalUnitIdList) -> list:
    return list(value)


def _deserialize_cbor(data: list) -> OrganizationalUnitIdList:
    return [item for item in data if item is not None]
