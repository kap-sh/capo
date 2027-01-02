"""Generated from Smithy shape ``com.amazonaws.applicationinsights#WorkloadList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_application_insights.types.workload

WorkloadList: TypeAlias = list["capo_application_insights.types.workload.Workload"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> WorkloadList:
    import capo_application_insights.types.workload

    out: WorkloadList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_application_insights.types.workload._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> WorkloadList:
    import capo_application_insights.types.workload

    out: WorkloadList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_application_insights.types.workload._deserialize_cbor(item))
    return out
