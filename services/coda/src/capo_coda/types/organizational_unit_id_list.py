"""Generated from Smithy shape ``com.amazonaws.coda#OrganizationalUnitIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_coda.types.organizational_unit_id

OrganizationalUnitIdList: TypeAlias = list[
    "capo_coda.types.organizational_unit_id.OrganizationalUnitId"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationalUnitIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_0(data: list) -> OrganizationalUnitIdList:
    return [item for item in data if item is not None]
