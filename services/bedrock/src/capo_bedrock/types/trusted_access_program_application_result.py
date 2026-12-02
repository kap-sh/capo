"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramApplicationResult``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError, SerializationError
from capo_bedrock.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock.types.trusted_access_program_provider_handoff


class TrustedAccessProgramApplicationResultProviderHandoffMember(
    TypedDict, closed=True
):
    providerHandoff: "capo_bedrock.types.trusted_access_program_provider_handoff.TrustedAccessProgramProviderHandoff"


TrustedAccessProgramApplicationResult: TypeAlias = (
    TrustedAccessProgramApplicationResultProviderHandoffMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: TrustedAccessProgramApplicationResult) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"TrustedAccessProgramApplicationResult: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "providerHandoff" in value:
        import capo_bedrock.types.trusted_access_program_provider_handoff

        return {
            "providerHandoff": capo_bedrock.types.trusted_access_program_provider_handoff.serialize_json(
                value["providerHandoff"]
            )
        }
    else:
        raise SerializationError(
            "TrustedAccessProgramApplicationResult: no variant present"
        )


def deserialize_json(data: dict) -> TrustedAccessProgramApplicationResult:
    if data.get("providerHandoff") is not None:
        import capo_bedrock.types.trusted_access_program_provider_handoff

        return {
            "providerHandoff": capo_bedrock.types.trusted_access_program_provider_handoff.deserialize_json(
                data["providerHandoff"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "TrustedAccessProgramApplicationResult: no recognized variant key"
        )


def redact_sensitive(value: TrustedAccessProgramApplicationResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "providerHandoff" in value:
        import capo_bedrock.types.trusted_access_program_provider_handoff

        out["providerHandoff"] = (
            capo_bedrock.types.trusted_access_program_provider_handoff.redact_sensitive(
                value["providerHandoff"]
            )
        )
    return out
