"""Generated from Smithy shape ``com.amazonaws.bedrock#GetTrustedAccessProgramRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.trusted_access_program_identifier


class GetTrustedAccessProgramRequest(TypedDict, closed=True):
    program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier"
    """<p>Identifier of the trusted access program.</p>"""
    project_identifier: NotRequired[
        "capo_bedrock.types.project_identifier.ProjectIdentifier"
    ]
    """<p>The ID or ARN of a named Bedrock project owned by the calling account in this Region. When omitted, resolves participation for the calling account, including participation inherited from its current organization. When specified, resolves participation for the project, including participation inherited from the account and its current organization. You cannot specify the default project. Omit this field to resolve its inherited participation. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTrustedAccessProgramRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetTrustedAccessProgramRequest:
    out: GetTrustedAccessProgramRequest = {}  # type: ignore[typeddict-item]
    if data.get("programIdentifier") is not None:
        out["program_identifier"] = data["programIdentifier"]
    else:
        out["program_identifier"] = ""
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    return out
