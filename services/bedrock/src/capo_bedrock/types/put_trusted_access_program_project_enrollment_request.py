"""Generated from Smithy shape ``com.amazonaws.bedrock#PutTrustedAccessProgramProjectEnrollmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.project_identifier
    import capo_bedrock.types.trusted_access_program_identifier
    import capo_bedrock.types.trusted_access_program_opt_in


class PutTrustedAccessProgramProjectEnrollmentRequest(TypedDict, closed=True):
    program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier"
    """<p>The identifier of the trusted access program.</p>"""
    project_identifier: "capo_bedrock.types.project_identifier.ProjectIdentifier"
    """<p>The id or ARN of the named Bedrock project. The default project is not supported; use PutTrustedAccessProgramAccountEnrollment for account-level enrollment. An ARN from another account, Region, or partition returns ValidationException. A project that does not exist in the calling account returns ResourceNotFoundException.</p>"""
    opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn"
    """<p>The enrollment preference to store. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutTrustedAccessProgramProjectEnrollmentRequest) -> dict:
    out: dict = {}
    import capo_bedrock.types.trusted_access_program_opt_in

    out["optIn"] = capo_bedrock.types.trusted_access_program_opt_in.serialize_json(
        value["opt_in"]
    )
    return out


def deserialize_json(data: dict) -> PutTrustedAccessProgramProjectEnrollmentRequest:
    out: PutTrustedAccessProgramProjectEnrollmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("programIdentifier") is not None:
        out["program_identifier"] = data["programIdentifier"]
    else:
        out["program_identifier"] = ""
    if data.get("projectIdentifier") is not None:
        out["project_identifier"] = data["projectIdentifier"]
    else:
        out["project_identifier"] = ""
    if data.get("optIn") is not None:
        import capo_bedrock.types.trusted_access_program_opt_in

        out["opt_in"] = (
            capo_bedrock.types.trusted_access_program_opt_in.deserialize_json(
                data["optIn"]
            )
        )
    else:
        import typing

        out["opt_in"] = typing.cast(
            "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn",
            "",
        )
    return out
