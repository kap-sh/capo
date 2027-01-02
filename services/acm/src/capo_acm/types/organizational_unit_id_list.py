"""Generated from Smithy shape ``com.amazonaws.acm#OrganizationalUnitIdList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_acm.types.organizational_unit_id

OrganizationalUnitIdList: TypeAlias = list[
    "capo_acm.types.organizational_unit_id.OrganizationalUnitId"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationalUnitIdList) -> list:
    return list(value)


def _deserialize_aws_json_1_1(data: list) -> OrganizationalUnitIdList:
    return [item for item in data if item is not None]
