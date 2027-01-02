"""Generated from Smithy shape ``com.amazonaws.health#DescribeEventDetailsForOrganizationFailedSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.organization_event_details_error_item

DescribeEventDetailsForOrganizationFailedSet: TypeAlias = list[
    "capo_health.types.organization_event_details_error_item.OrganizationEventDetailsErrorItem"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> DescribeEventDetailsForOrganizationFailedSet:
    import capo_health.types.organization_event_details_error_item

    out: DescribeEventDetailsForOrganizationFailedSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_event_details_error_item._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DescribeEventDetailsForOrganizationFailedSet:
    import capo_health.types.organization_event_details_error_item

    out: DescribeEventDetailsForOrganizationFailedSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_event_details_error_item._deserialize_cbor(
                item
            )
        )
    return out
