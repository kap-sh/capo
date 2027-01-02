"""Generated from Smithy shape ``com.amazonaws.servicecatalog#TagOptionSummaries``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_service_catalog.types.tag_option_summary

TagOptionSummaries: TypeAlias = list[
    "capo_service_catalog.types.tag_option_summary.TagOptionSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> TagOptionSummaries:
    import capo_service_catalog.types.tag_option_summary

    out: TagOptionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.tag_option_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> TagOptionSummaries:
    import capo_service_catalog.types.tag_option_summary

    out: TagOptionSummaries = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_service_catalog.types.tag_option_summary._deserialize_cbor(item)
        )
    return out
