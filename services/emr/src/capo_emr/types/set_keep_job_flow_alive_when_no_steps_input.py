"""Generated from Smithy shape ``com.amazonaws.emr#SetKeepJobFlowAliveWhenNoStepsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean
    import capo_emr.types.xml_string_list


class SetKeepJobFlowAliveWhenNoStepsInput(TypedDict, closed=True):
    job_flow_ids: NotRequired["capo_emr.types.xml_string_list.XmlStringList"]
    """<p>A list of strings that uniquely identify the clusters to protect. This identifier is returned by <a href="https://docs.aws.amazon.com/emr/latest/APIReference/API_RunJobFlow.html">RunJobFlow</a> and can also be obtained from <a href="https://docs.aws.amazon.com/emr/latest/APIReference/API_DescribeJobFlows.html">DescribeJobFlows</a>.</p>"""
    keep_job_flow_alive_when_no_steps: NotRequired["capo_emr.types.boolean.Boolean"]
    """<p>A Boolean that indicates whether to terminate the cluster after all steps are executed.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetKeepJobFlowAliveWhenNoStepsInput) -> dict:
    out: dict = {}
    if "job_flow_ids" in value:
        import capo_emr.types.xml_string_list

        out["JobFlowIds"] = capo_emr.types.xml_string_list._serialize_aws_json_1_1(
            value["job_flow_ids"]
        )
    if "keep_job_flow_alive_when_no_steps" in value:
        out["KeepJobFlowAliveWhenNoSteps"] = value["keep_job_flow_alive_when_no_steps"]
    return out
