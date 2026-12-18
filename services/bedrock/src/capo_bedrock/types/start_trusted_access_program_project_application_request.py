"""Generated from Smithy shape ``com.amazonaws.bedrock#StartTrustedAccessProgramProjectApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.trusted_access_program_identifier


class StartTrustedAccessProgramProjectApplicationRequest(TypedDict, closed=True):
    program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier"
    """<p>Identifier of the trusted access program.</p>"""
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The id or ARN of the named Bedrock project. The default project is not supported; use StartTrustedAccessProgramAccountApplication for an account-level application. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartTrustedAccessProgramProjectApplicationRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StartTrustedAccessProgramProjectApplicationRequest:
    out: StartTrustedAccessProgramProjectApplicationRequest = {}  # type: ignore[typeddict-item]
    if data.get("programIdentifier") is not None:
        out["program_identifier"] = data["programIdentifier"]
    else:
        out["program_identifier"] = ""
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    else:
        out["project_identifier"] = ""
    return out
