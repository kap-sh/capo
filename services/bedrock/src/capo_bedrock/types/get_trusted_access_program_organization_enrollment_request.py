"""Generated from Smithy shape ``com.amazonaws.bedrock#GetTrustedAccessProgramOrganizationEnrollmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_identifier


class GetTrustedAccessProgramOrganizationEnrollmentRequest(TypedDict, closed=True):
    program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier"
    """<p>The identifier of the trusted access program.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetTrustedAccessProgramOrganizationEnrollmentRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(
    data: dict,
) -> GetTrustedAccessProgramOrganizationEnrollmentRequest:
    out: GetTrustedAccessProgramOrganizationEnrollmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("programIdentifier") is not None:
        out["program_identifier"] = data["programIdentifier"]
    else:
        out["program_identifier"] = ""
    return out
