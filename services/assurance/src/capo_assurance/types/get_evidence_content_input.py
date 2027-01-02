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
def _serialize_cbor(value: GetEvidenceContentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["evidenceId"] = value["evidence_id"]
    if "evidence_version" in value:
        out["evidenceVersion"] = value["evidence_version"]
    out["project"] = value["project"]
    return out
