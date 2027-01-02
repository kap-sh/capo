"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#CustomReflectionConfiguration``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    DeserializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.episodic_reflection_override


class CustomReflectionConfigurationEpisodicReflectionOverrideMember(
    TypedDict, closed=True
):
    episodicReflectionOverride: "capo_bedrock_agentcore_control.types.episodic_reflection_override.EpisodicReflectionOverride"


CustomReflectionConfiguration: TypeAlias = (
    CustomReflectionConfigurationEpisodicReflectionOverrideMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomReflectionConfiguration:
    if data.get("episodicReflectionOverride") is not None:
        import capo_bedrock_agentcore_control.types.episodic_reflection_override

        return {
            "episodicReflectionOverride": capo_bedrock_agentcore_control.types.episodic_reflection_override._deserialize_json(
                data["episodicReflectionOverride"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "CustomReflectionConfiguration: no recognized variant key"
        )


def _redact_sensitive(value: CustomReflectionConfiguration) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "episodicReflectionOverride" in value:
        import capo_bedrock_agentcore_control.types.episodic_reflection_override

        out["episodicReflectionOverride"] = (
            capo_bedrock_agentcore_control.types.episodic_reflection_override._redact_sensitive(
                value["episodicReflectionOverride"]
            )
        )
    return out
