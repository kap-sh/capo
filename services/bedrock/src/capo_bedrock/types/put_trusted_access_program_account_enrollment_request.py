"""Generated from Smithy shape ``com.amazonaws.bedrock#PutTrustedAccessProgramAccountEnrollmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_identifier
    import capo_bedrock.types.trusted_access_program_opt_in


class PutTrustedAccessProgramAccountEnrollmentRequest(TypedDict, closed=True):
    program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier"
    """<p>The identifier of the trusted access program.</p>"""
    opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn"
    """<p>The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: PutTrustedAccessProgramAccountEnrollmentRequest) -> dict:
    out: dict = {}
    import capo_bedrock.types.trusted_access_program_opt_in

    out["optIn"] = capo_bedrock.types.trusted_access_program_opt_in._serialize_json(
        value["opt_in"]
    )
    return out
