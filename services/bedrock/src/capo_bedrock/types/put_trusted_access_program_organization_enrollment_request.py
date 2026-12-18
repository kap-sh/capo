"""Generated from Smithy shape ``com.amazonaws.bedrock#PutTrustedAccessProgramOrganizationEnrollmentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_identifier
    import capo_bedrock.types.trusted_access_program_opt_in


class PutTrustedAccessProgramOrganizationEnrollmentRequest(TypedDict, closed=True):
    program_identifier: "capo_bedrock.types.trusted_access_program_identifier.TrustedAccessProgramIdentifier"
    """<p>The identifier of the trusted access program.</p>"""
    opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn"
    """<p>The enrollment preference to store for the organization. A transition to enabled accepts the program's terms. Changing the preference records a new updatedAt. Repeating the same stored preference preserves updatedAt.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PutTrustedAccessProgramOrganizationEnrollmentRequest) -> dict:
    out: dict = {}
    import capo_bedrock.types.trusted_access_program_opt_in

    out["optIn"] = capo_bedrock.types.trusted_access_program_opt_in.serialize_json(
        value["opt_in"]
    )
    return out


def deserialize_json(
    data: dict,
) -> PutTrustedAccessProgramOrganizationEnrollmentRequest:
    out: PutTrustedAccessProgramOrganizationEnrollmentRequest = {}  # type: ignore[typeddict-item]
    if data.get("programIdentifier") is not None:
        out["program_identifier"] = data["programIdentifier"]
    else:
        out["program_identifier"] = ""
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
