"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ServiceActionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.service_action_summary

ServiceActionSummaries: TypeAlias = list[
    "capo_service_catalog.types.service_action_summary.ServiceActionSummary"
]


# --- awsJson1_1 ser/de ---
def deserialize_aws_json_1_1(data: list) -> ServiceActionSummaries:
    import capo_service_catalog.types.service_action_summary

    out: ServiceActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.service_action_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def deserialize_cbor(data: list) -> ServiceActionSummaries:
    import capo_service_catalog.types.service_action_summary

    out: ServiceActionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.service_action_summary.deserialize_cbor(item)
        )
    return out
