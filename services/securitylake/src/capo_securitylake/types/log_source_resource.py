"""Generated from Smithy shape ``com.amazonaws.securitylake#LogSourceResource``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_securitylake.errors import DeserializationError, SerializationError
from capo_securitylake.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_securitylake.types.aws_log_source_resource
    import capo_securitylake.types.custom_log_source_resource


class LogSourceResourceAwsLogSourceMember(TypedDict, closed=True):
    awsLogSource: "capo_securitylake.types.aws_log_source_resource.AwsLogSourceResource"


class LogSourceResourceCustomLogSourceMember(TypedDict, closed=True):
    customLogSource: (
        "capo_securitylake.types.custom_log_source_resource.CustomLogSourceResource"
    )


LogSourceResource: TypeAlias = (
    LogSourceResourceAwsLogSourceMember
    | LogSourceResourceCustomLogSourceMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: LogSourceResource) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"LogSourceResource: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "awsLogSource" in value:
        import capo_securitylake.types.aws_log_source_resource

        return {
            "awsLogSource": capo_securitylake.types.aws_log_source_resource._serialize_json(
                value["awsLogSource"]
            )
        }
    elif "customLogSource" in value:
        import capo_securitylake.types.custom_log_source_resource

        return {
            "customLogSource": capo_securitylake.types.custom_log_source_resource._serialize_json(
                value["customLogSource"]
            )
        }
    else:
        raise SerializationError("LogSourceResource: no variant present")


def _deserialize_json(data: dict) -> LogSourceResource:
    if data.get("awsLogSource") is not None:
        import capo_securitylake.types.aws_log_source_resource

        return {
            "awsLogSource": capo_securitylake.types.aws_log_source_resource._deserialize_json(
                data["awsLogSource"]
            )
        }
    elif data.get("customLogSource") is not None:
        import capo_securitylake.types.custom_log_source_resource

        return {
            "customLogSource": capo_securitylake.types.custom_log_source_resource._deserialize_json(
                data["customLogSource"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("LogSourceResource: no recognized variant key")
