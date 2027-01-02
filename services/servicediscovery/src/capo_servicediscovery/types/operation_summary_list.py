"""Generated from Smithy shape ``com.amazonaws.servicediscovery#OperationSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_servicediscovery.types.operation_summary

OperationSummaryList: TypeAlias = list[
    "capo_servicediscovery.types.operation_summary.OperationSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> OperationSummaryList:
    import capo_servicediscovery.types.operation_summary

    out: OperationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_servicediscovery.types.operation_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> OperationSummaryList:
    import capo_servicediscovery.types.operation_summary

    out: OperationSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_servicediscovery.types.operation_summary._deserialize_cbor(item)
        )
    return out
