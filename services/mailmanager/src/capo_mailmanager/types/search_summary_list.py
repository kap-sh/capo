"""Generated from Smithy shape ``com.amazonaws.mailmanager#SearchSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mailmanager.types.search_summary

SearchSummaryList: TypeAlias = list[
    "capo_mailmanager.types.search_summary.SearchSummary"
]


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: list) -> SearchSummaryList:
    import capo_mailmanager.types.search_summary

    out: SearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_mailmanager.types.search_summary._deserialize_aws_json_1_0(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SearchSummaryList:
    import capo_mailmanager.types.search_summary

    out: SearchSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mailmanager.types.search_summary._deserialize_cbor(item))
    return out
