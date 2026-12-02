"""Generated from Smithy shape ``com.amazonaws.assurance#GetEvidenceContentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.project_name


class GetEvidenceContentInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of this governance environment.</p>"""
    evidence_id: "str"
    """<p>The unique identifier of the evidence item.</p>"""
    evidence_version: NotRequired["int"]
    """<p>The version of the evidence to get. To get the latest version, omit this parameter.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The name of the project.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: GetEvidenceContentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["evidenceId"] = value["evidence_id"]
    if "evidence_version" in value:
        out["evidenceVersion"] = value["evidence_version"]
    out["project"] = value["project"]
    return out


def deserialize_cbor(data: dict) -> GetEvidenceContentInput:
    out: GetEvidenceContentInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("evidenceId") is not None:
        out["evidence_id"] = data["evidenceId"]
    else:
        out["evidence_id"] = ""
    if data.get("evidenceVersion") is not None:
        out["evidence_version"] = data["evidenceVersion"]
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    return out
