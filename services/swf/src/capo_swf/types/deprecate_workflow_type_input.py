"""Generated from Smithy shape ``com.amazonaws.swf#DeprecateWorkflowTypeInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_swf.types.domain_name
    import capo_swf.types.workflow_type


class DeprecateWorkflowTypeInput(TypedDict, closed=True):
    domain: "capo_swf.types.domain_name.DomainName"
    """<p>The name of the domain in which the workflow type is registered.</p>"""
    workflow_type: "capo_swf.types.workflow_type.WorkflowType"
    """<p>The workflow type to deprecate.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DeprecateWorkflowTypeInput) -> dict:
    out: dict = {}
    out["domain"] = value["domain"]
    import capo_swf.types.workflow_type

    out["workflowType"] = capo_swf.types.workflow_type._serialize_aws_json_1_0(
        value["workflow_type"]
    )
    return out
