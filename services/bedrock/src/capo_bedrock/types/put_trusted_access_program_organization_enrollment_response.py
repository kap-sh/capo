"""Generated from Smithy shape ``com.amazonaws.bedrock#PutTrustedAccessProgramOrganizationEnrollmentResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.timestamp
    import capo_bedrock.types.trusted_access_program_opt_in


class PutTrustedAccessProgramOrganizationEnrollmentResponse(TypedDict, closed=True):
    opt_in: "capo_bedrock.types.trusted_access_program_opt_in.TrustedAccessProgramOptIn"
    """<p>Stored preference at the addressed scope. A missing enrollment returns inherit without updatedAt.</p>"""
    updated_at: "capo_bedrock.types.timestamp.Timestamp"
    """<p>The time the stored enrollment setting last changed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(
    value: PutTrustedAccessProgramOrganizationEnrollmentResponse,
) -> dict:
    out: dict = {}
    import capo_bedrock.types.trusted_access_program_opt_in

    out["optIn"] = capo_bedrock.types.trusted_access_program_opt_in.serialize_json(
        value["opt_in"]
    )
    import capo_bedrock.types.timestamp

    out["updatedAt"] = capo_bedrock.types.timestamp.serialize_json(value["updated_at"])
    return out


def deserialize_json(
    data: dict,
) -> PutTrustedAccessProgramOrganizationEnrollmentResponse:
    out: PutTrustedAccessProgramOrganizationEnrollmentResponse = {}  # type: ignore[typeddict-item]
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
    if data.get("updatedAt") is not None:
        import capo_bedrock.types.timestamp

        out["updated_at"] = capo_bedrock.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
