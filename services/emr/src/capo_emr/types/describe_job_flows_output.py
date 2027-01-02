"""Generated from Smithy shape ``com.amazonaws.emr#DescribeJobFlowsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.job_flow_detail_list


class DescribeJobFlowsOutput(TypedDict, closed=True):
    job_flows: NotRequired["capo_emr.types.job_flow_detail_list.JobFlowDetailList"]
    """<p>A list of job flows matching the parameters supplied.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeJobFlowsOutput:
    out: DescribeJobFlowsOutput = {}  # type: ignore[typeddict-item]
    if data.get("JobFlows") is not None:
        import capo_emr.types.job_flow_detail_list

        out["job_flows"] = (
            capo_emr.types.job_flow_detail_list._deserialize_aws_json_1_1(
                data["JobFlows"]
            )
        )
    return out
