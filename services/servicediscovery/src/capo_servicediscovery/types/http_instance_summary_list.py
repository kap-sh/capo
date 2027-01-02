"""Generated from Smithy shape ``com.amazonaws.servicediscovery#HttpInstanceSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.http_instance_summary

HttpInstanceSummaryList: TypeAlias = list[
    "capo_servicediscovery.types.http_instance_summary.HttpInstanceSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> HttpInstanceSummaryList:
    import capo_servicediscovery.types.http_instance_summary

    out: HttpInstanceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_servicediscovery.types.http_instance_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> HttpInstanceSummaryList:
    import capo_servicediscovery.types.http_instance_summary

    out: HttpInstanceSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_servicediscovery.types.http_instance_summary._deserialize_cbor(item)
        )
    return out
