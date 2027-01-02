"""Generated from Smithy shape ``com.amazonaws.health#OrganizationEventArnsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_arn

OrganizationEventArnsList: TypeAlias = list["capo_health.types.event_arn.eventArn"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationEventArnsList) -> list:
    return list(value)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationEventArnsList) -> list:
    return list(value)
