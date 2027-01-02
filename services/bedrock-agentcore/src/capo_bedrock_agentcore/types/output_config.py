"""Generated from Smithy shape ``com.amazonaws.bedrockagentcore#OutputConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore.errors import DeserializationError, SerializationError
from capo_bedrock_agentcore.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore.types.cloud_watch_output_config


class OutputConfigCloudWatchConfigMember(TypedDict, closed=True):
    cloudWatchConfig: (
        "capo_bedrock_agentcore.types.cloud_watch_output_config.CloudWatchOutputConfig"
    )


OutputConfig: TypeAlias = OutputConfigCloudWatchConfigMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: OutputConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"OutputConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "cloudWatchConfig" in value:
        import capo_bedrock_agentcore.types.cloud_watch_output_config

        return {
            "cloudWatchConfig": capo_bedrock_agentcore.types.cloud_watch_output_config._serialize_json(
                value["cloudWatchConfig"]
            )
        }
    else:
        raise SerializationError("OutputConfig: no variant present")


def _deserialize_json(data: dict) -> OutputConfig:
    if data.get("cloudWatchConfig") is not None:
        import capo_bedrock_agentcore.types.cloud_watch_output_config

        return {
            "cloudWatchConfig": capo_bedrock_agentcore.types.cloud_watch_output_config._deserialize_json(
                data["cloudWatchConfig"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("OutputConfig: no recognized variant key")
