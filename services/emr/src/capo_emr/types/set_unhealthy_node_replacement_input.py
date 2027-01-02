"""Generated from Smithy shape ``com.amazonaws.emr#SetUnhealthyNodeReplacementInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.boolean_object
    import capo_emr.types.xml_string_list


class SetUnhealthyNodeReplacementInput(TypedDict, closed=True):
    job_flow_ids: NotRequired["capo_emr.types.xml_string_list.XmlStringList"]
    """<p>The list of strings that uniquely identify the clusters for which to turn on unhealthy node replacement. You can get these identifiers by running the <a>RunJobFlow</a> or the <a>DescribeJobFlows</a> operations.</p>"""
    unhealthy_node_replacement: NotRequired[
        "capo_emr.types.boolean_object.BooleanObject"
    ]
    """<p>Indicates whether to turn on or turn off graceful unhealthy node replacement.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SetUnhealthyNodeReplacementInput) -> dict:
    out: dict = {}
    if "job_flow_ids" in value:
        import capo_emr.types.xml_string_list

        out["JobFlowIds"] = capo_emr.types.xml_string_list._serialize_aws_json_1_1(
            value["job_flow_ids"]
        )
    if "unhealthy_node_replacement" in value:
        out["UnhealthyNodeReplacement"] = value["unhealthy_node_replacement"]
    return out
