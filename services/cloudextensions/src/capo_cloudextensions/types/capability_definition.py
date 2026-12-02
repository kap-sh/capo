"""Generated from Smithy shape ``com.amazonaws.cloudextensions#CapabilityDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudextensions.errors import DeserializationError, SerializationError
from capo_cloudextensions.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudextensions.types.aws_service_capability
    import capo_cloudextensions.types.exec_capability
    import capo_cloudextensions.types.file_system_capability


class CapabilityDefinitionFilesystemMember(TypedDict, closed=True):
    filesystem: "capo_cloudextensions.types.file_system_capability.FileSystemCapability"


class CapabilityDefinitionAwsMember(TypedDict, closed=True):
    aws: "capo_cloudextensions.types.aws_service_capability.AwsServiceCapability"


class CapabilityDefinitionExecMember(TypedDict, closed=True):
    exec: "capo_cloudextensions.types.exec_capability.ExecCapability"


CapabilityDefinition: TypeAlias = (
    CapabilityDefinitionFilesystemMember
    | CapabilityDefinitionAwsMember
    | CapabilityDefinitionExecMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: CapabilityDefinition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"CapabilityDefinition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "filesystem" in value:
        import capo_cloudextensions.types.file_system_capability

        return {
            "filesystem": capo_cloudextensions.types.file_system_capability.serialize_json(
                value["filesystem"]
            )
        }
    elif "aws" in value:
        import capo_cloudextensions.types.aws_service_capability

        return {
            "aws": capo_cloudextensions.types.aws_service_capability.serialize_json(
                value["aws"]
            )
        }
    elif "exec" in value:
        import capo_cloudextensions.types.exec_capability

        return {
            "exec": capo_cloudextensions.types.exec_capability.serialize_json(
                value["exec"]
            )
        }
    else:
        raise SerializationError("CapabilityDefinition: no variant present")


def deserialize_json(data: dict) -> CapabilityDefinition:
    if data.get("filesystem") is not None:
        import capo_cloudextensions.types.file_system_capability

        return {
            "filesystem": capo_cloudextensions.types.file_system_capability.deserialize_json(
                data["filesystem"]
            )
        }
    elif data.get("aws") is not None:
        import capo_cloudextensions.types.aws_service_capability

        return {
            "aws": capo_cloudextensions.types.aws_service_capability.deserialize_json(
                data["aws"]
            )
        }
    elif data.get("exec") is not None:
        import capo_cloudextensions.types.exec_capability

        return {
            "exec": capo_cloudextensions.types.exec_capability.deserialize_json(
                data["exec"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("CapabilityDefinition: no recognized variant key")
