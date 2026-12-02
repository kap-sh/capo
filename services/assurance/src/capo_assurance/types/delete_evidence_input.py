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
def serialize_cbor(value: DeleteEvidenceInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["evidenceId"] = value["evidence_id"]
    out["project"] = value["project"]
    return out


def deserialize_cbor(data: dict) -> DeleteEvidenceInput:
    out: DeleteEvidenceInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    return out
