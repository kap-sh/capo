"""Generated from Smithy shape ``com.amazonaws.imagebuilder#OrganizationArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_imagebuilder.types.organization_arn

OrganizationArnList: TypeAlias = list[
    "capo_imagebuilder.types.organization_arn.OrganizationArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: OrganizationArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> OrganizationArnList:
    return [item for item in data if item is not None]
