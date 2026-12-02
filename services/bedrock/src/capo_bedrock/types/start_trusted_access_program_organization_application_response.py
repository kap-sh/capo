"""Generated from Smithy shape ``com.amazonaws.bedrock#StartTrustedAccessProgramOrganizationApplicationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_application_result


class StartTrustedAccessProgramOrganizationApplicationResponse(TypedDict, closed=True):
    result: "capo_bedrock.types.trusted_access_program_application_result.TrustedAccessProgramApplicationResult"
    """<p>Provider handoff for the calling account's current organization.</p>"""


# --- restJson1 ser/de ---
def serialize_json(
    value: StartTrustedAccessProgramOrganizationApplicationResponse,
) -> dict:
    out: dict = {}
    import capo_bedrock.types.trusted_access_program_application_result

    out["result"] = (
        capo_bedrock.types.trusted_access_program_application_result.serialize_json(
            value["result"]
        )
    )
    return out


def deserialize_json(
    data: dict,
) -> StartTrustedAccessProgramOrganizationApplicationResponse:
    out: StartTrustedAccessProgramOrganizationApplicationResponse = {}  # type: ignore[typeddict-item]
    if data.get("result") is not None:
        import capo_bedrock.types.trusted_access_program_application_result

        out["result"] = (
            capo_bedrock.types.trusted_access_program_application_result.deserialize_json(
                data["result"]
            )
        )
    else:
        out["result"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(
    value: StartTrustedAccessProgramOrganizationApplicationResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "result" in value:
        import capo_bedrock.types.trusted_access_program_application_result

        out["result"] = (
            capo_bedrock.types.trusted_access_program_application_result.redact_sensitive(
                value["result"]
            )
        )
    return out
