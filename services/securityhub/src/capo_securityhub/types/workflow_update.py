"""Generated from Smithy shape ``com.amazonaws.securityhub#WorkflowUpdate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.workflow_status


class WorkflowUpdate(TypedDict, closed=True):
    status: NotRequired["capo_securityhub.types.workflow_status.WorkflowStatus"]
    """<p>The status of the investigation into the finding. The workflow status is specific to an individual finding. It does not affect the generation of new findings. For example, setting the workflow status to <code>SUPPRESSED</code> or <code>RESOLVED</code> does not prevent a new finding for the same issue.</p> <p>The allowed values are the following.</p> <ul> <li> <p> <code>NEW</code> - The initial state of a finding, before it is reviewed.</p> <p>Security Hub CSPM also resets <code>WorkFlowStatus</code> from <code>NOTIFIED</code> or <code>RESOLVED</code> to <code>NEW</code> in the following cases:</p> <ul> <li> <p>The record state changes from <code>ARCHIVED</code> to <code>ACTIVE</code>.</p> </li> <li> <p>The compliance status changes from <code>PASSED</code> to either <code>WARNING</code>, <code>FAILED</code>, or <code>NOT_AVAILABLE</code>.</p> </li> </ul> </li> <li> <p> <code>NOTIFIED</code> - Indicates that you notified the resource owner about the security issue. Used when the initial reviewer is not the resource owner, and needs intervention from the resource owner.</p> </li> <li> <p> <code>RESOLVED</code> - The finding was reviewed and remediated and is now considered resolved.</p> </li> <li> <p> <code>SUPPRESSED</code> - Indicates that you reviewed the finding and don't believe that any action is needed. The finding is no longer updated.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _serialize_json(value: WorkflowUpdate) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_securityhub.types.workflow_status

        out["Status"] = capo_securityhub.types.workflow_status._serialize_json(
            value["status"]
        )
    return out


def _deserialize_json(data: dict) -> WorkflowUpdate:
    out: WorkflowUpdate = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_securityhub.types.workflow_status

        out["status"] = capo_securityhub.types.workflow_status._deserialize_json(
            data["Status"]
        )
    return out
