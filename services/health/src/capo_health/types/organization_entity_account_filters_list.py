"""Generated from Smithy shape ``com.amazonaws.health#OrganizationEntityAccountFiltersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_health.types.entity_account_filter

OrganizationEntityAccountFiltersList: TypeAlias = list[
    "capo_health.types.entity_account_filter.EntityAccountFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OrganizationEntityAccountFiltersList) -> list:
    import capo_health.types.entity_account_filter

    out: list = []
    for item in value:
        out.append(
            capo_health.types.entity_account_filter._serialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationEntityAccountFiltersList) -> list:
    import capo_health.types.entity_account_filter

    out: list = []
    for item in value:
        out.append(capo_health.types.entity_account_filter._serialize_cbor(item))
    return out
