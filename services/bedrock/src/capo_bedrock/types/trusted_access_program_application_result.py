"""Generated from Smithy shape ``com.amazonaws.bedrock#TrustedAccessProgramApplicationResult``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock.errors import DeserializationError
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
def _deserialize_json(data: dict) -> TrustedAccessProgramApplicationResult:
    if data.get("providerHandoff") is not None:
        import capo_bedrock.types.trusted_access_program_provider_handoff

        return {
            "providerHandoff": capo_bedrock.types.trusted_access_program_provider_handoff._deserialize_json(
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


def _redact_sensitive(value: TrustedAccessProgramApplicationResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "providerHandoff" in value:
        import capo_bedrock.types.trusted_access_program_provider_handoff

        out["providerHandoff"] = (
            capo_bedrock.types.trusted_access_program_provider_handoff._redact_sensitive(
                value["providerHandoff"]
            )
        )
    return out
