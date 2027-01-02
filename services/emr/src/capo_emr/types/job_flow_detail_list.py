"""Generated from Smithy shape ``com.amazonaws.emr#JobFlowDetailList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.job_flow_detail

JobFlowDetailList: TypeAlias = list["capo_emr.types.job_flow_detail.JobFlowDetail"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> JobFlowDetailList:
    import capo_emr.types.job_flow_detail

    out: JobFlowDetailList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.job_flow_detail._deserialize_aws_json_1_1(item))
    return out
