"""Generated from Smithy shape ``com.amazonaws.health#OrganizationEventDetailFiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.event_account_filter

OrganizationEventDetailFiltersList: TypeAlias = list[
    "capo_health.types.event_account_filter.EventAccountFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationEventDetailFiltersList) -> list:
    import capo_health.types.event_account_filter

    out: list = []
    for item in value:
        out.append(capo_health.types.event_account_filter._serialize_aws_json_1_1(item))
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationEventDetailFiltersList) -> list:
    import capo_health.types.event_account_filter

    out: list = []
    for item in value:
        out.append(capo_health.types.event_account_filter._serialize_cbor(item))
    return out
