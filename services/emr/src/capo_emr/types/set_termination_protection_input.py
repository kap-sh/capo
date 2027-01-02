"""Generated from Smithy shape ``com.amazonaws.emr#SetTerminationProtectionInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean
    import capo_emr.types.xml_string_list


class SetTerminationProtectionInput(TypedDict, closed=True):
    job_flow_ids: NotRequired["capo_emr.types.xml_string_list.XmlStringList"]
    """<p> A list of strings that uniquely identify the clusters to protect. This identifier is returned by <a>RunJobFlow</a> and can also be obtained from <a>DescribeJobFlows</a> . </p>"""
    termination_protected: NotRequired["capo_emr.types.boolean.Boolean"]
    """<p>A Boolean that indicates whether to protect the cluster and prevent the Amazon EC2 instances in the cluster from shutting down due to API calls, user intervention, or job-flow error.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetTerminationProtectionInput) -> dict:
    out: dict = {}
    if "job_flow_ids" in value:
        import capo_emr.types.xml_string_list

        out["JobFlowIds"] = capo_emr.types.xml_string_list._serialize_aws_json_1_1(
            value["job_flow_ids"]
        )
    if "termination_protected" in value:
        out["TerminationProtected"] = value["termination_protected"]
    return out
