"""Generated from Smithy shape ``com.amazonaws.health#DescribeAffectedEntitiesForOrganizationFailedSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.organization_affected_entities_error_item

DescribeAffectedEntitiesForOrganizationFailedSet: TypeAlias = list[
    "capo_health.types.organization_affected_entities_error_item.OrganizationAffectedEntitiesErrorItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> DescribeAffectedEntitiesForOrganizationFailedSet:
    import capo_health.types.organization_affected_entities_error_item

    out: DescribeAffectedEntitiesForOrganizationFailedSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_affected_entities_error_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DescribeAffectedEntitiesForOrganizationFailedSet:
    import capo_health.types.organization_affected_entities_error_item

    out: DescribeAffectedEntitiesForOrganizationFailedSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_affected_entities_error_item._deserialize_cbor(
                item
            )
        )
    return out
