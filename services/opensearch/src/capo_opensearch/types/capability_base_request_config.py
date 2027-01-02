"""Generated from Smithy shape ``com.amazonaws.opensearch#CapabilityBaseRequestConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_opensearch.errors import SerializationError
from capo_opensearch.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_opensearch.types.ai_config


class CapabilityBaseRequestConfigAiConfigMember(TypedDict, closed=True):
    aiConfig: "capo_opensearch.types.ai_config.AIConfig"


CapabilityBaseRequestConfig: TypeAlias = (
    CapabilityBaseRequestConfigAiConfigMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: CapabilityBaseRequestConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CapabilityBaseRequestConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "aiConfig" in value:
        import capo_opensearch.types.ai_config

        return {
            "aiConfig": capo_opensearch.types.ai_config._serialize_json(
                value["aiConfig"]
            )
        }
    else:
        raise SerializationError("CapabilityBaseRequestConfig: no variant present")
