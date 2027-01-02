"""Generated from Smithy shape ``com.amazonaws.organizations#OrganizationalUnits``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_organizations.types.organizational_unit

OrganizationalUnits: TypeAlias = list[
    "capo_organizations.types.organizational_unit.OrganizationalUnit"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OrganizationalUnits:
    import capo_organizations.types.organizational_unit

    out: OrganizationalUnits = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_organizations.types.organizational_unit._deserialize_aws_json_1_1(item)
        )
    return out
