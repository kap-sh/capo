"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteEvidenceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name


class DeleteEvidenceInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    evidence_id: "str"
    """<p>The unique identifier of the evidence item.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DeleteEvidenceInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["evidenceId"] = value["evidence_id"]
    out["project"] = value["project"]
    return out
