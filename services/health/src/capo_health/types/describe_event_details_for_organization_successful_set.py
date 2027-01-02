"""Generated from Smithy shape ``com.amazonaws.health#DescribeEventDetailsForOrganizationSuccessfulSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.organization_event_details

DescribeEventDetailsForOrganizationSuccessfulSet: TypeAlias = list[
    "capo_health.types.organization_event_details.OrganizationEventDetails"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: list,
) -> DescribeEventDetailsForOrganizationSuccessfulSet:
    import capo_health.types.organization_event_details

    out: DescribeEventDetailsForOrganizationSuccessfulSet = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_health.types.organization_event_details._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> DescribeEventDetailsForOrganizationSuccessfulSet:
    import capo_health.types.organization_event_details

    out: DescribeEventDetailsForOrganizationSuccessfulSet = []
    for item in data:
        if item is None:
            continue
        out.append(capo_health.types.organization_event_details._deserialize_cbor(item))
    return out
