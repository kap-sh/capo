"""Generated from Smithy shape ``com.amazonaws.bedrock#StartTrustedAccessProgramAccountApplicationResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_application_result


class StartTrustedAccessProgramAccountApplicationResponse(TypedDict, closed=True):
    result: "capo_bedrock.types.trusted_access_program_application_result.TrustedAccessProgramApplicationResult"
    """<p>Provider handoff for the calling account.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartTrustedAccessProgramAccountApplicationResponse) -> dict:
    out: dict = {}
    import capo_bedrock.types.trusted_access_program_application_result

    out["result"] = (
        capo_bedrock.types.trusted_access_program_application_result.serialize_json(
            value["result"]
        )
    )
    return out


def deserialize_json(data: dict) -> StartTrustedAccessProgramAccountApplicationResponse:
    out: StartTrustedAccessProgramAccountApplicationResponse = {}  # type: ignore[typeddict-item]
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
    value: StartTrustedAccessProgramAccountApplicationResponse,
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
