"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ResourceConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_amplifygen3.errors import DeserializationError, SerializationError
from capo_amplifygen3.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_amplifygen3.types.bedrock_configuration
    import capo_amplifygen3.types.custom_configuration
    import capo_amplifygen3.types.dsql_configuration
    import capo_amplifygen3.types.s3_configuration


class ResourceConfigurationS3Member(TypedDict, closed=True):
    S3: "capo_amplifygen3.types.s3_configuration.S3Configuration"


class ResourceConfigurationDsqlMember(TypedDict, closed=True):
    Dsql: "capo_amplifygen3.types.dsql_configuration.DsqlConfiguration"


class ResourceConfigurationBedrockMember(TypedDict, closed=True):
    Bedrock: "capo_amplifygen3.types.bedrock_configuration.BedrockConfiguration"


class ResourceConfigurationCustomMember(TypedDict, closed=True):
    Custom: "capo_amplifygen3.types.custom_configuration.CustomConfiguration"


ResourceConfiguration: TypeAlias = (
    ResourceConfigurationS3Member
    | ResourceConfigurationDsqlMember
    | ResourceConfigurationBedrockMember
    | ResourceConfigurationCustomMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: ResourceConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "S3" in value:
        import capo_amplifygen3.types.s3_configuration

        return {
            "S3": capo_amplifygen3.types.s3_configuration._serialize_json(value["S3"])
        }
    elif "Dsql" in value:
        import capo_amplifygen3.types.dsql_configuration

        return {
            "Dsql": capo_amplifygen3.types.dsql_configuration._serialize_json(
                value["Dsql"]
            )
        }
    elif "Bedrock" in value:
        import capo_amplifygen3.types.bedrock_configuration

        return {
            "Bedrock": capo_amplifygen3.types.bedrock_configuration._serialize_json(
                value["Bedrock"]
            )
        }
    elif "Custom" in value:
        import capo_amplifygen3.types.custom_configuration

        return {
            "Custom": capo_amplifygen3.types.custom_configuration._serialize_json(
                value["Custom"]
            )
        }
    else:
        raise SerializationError("ResourceConfiguration: no variant present")


def _deserialize_json(data: dict) -> ResourceConfiguration:
    if data.get("S3") is not None:
        import capo_amplifygen3.types.s3_configuration

        return {
            "S3": capo_amplifygen3.types.s3_configuration._deserialize_json(data["S3"])
        }
    elif data.get("Dsql") is not None:
        import capo_amplifygen3.types.dsql_configuration

        return {
            "Dsql": capo_amplifygen3.types.dsql_configuration._deserialize_json(
                data["Dsql"]
            )
        }
    elif data.get("Bedrock") is not None:
        import capo_amplifygen3.types.bedrock_configuration

        return {
            "Bedrock": capo_amplifygen3.types.bedrock_configuration._deserialize_json(
                data["Bedrock"]
            )
        }
    elif data.get("Custom") is not None:
        import capo_amplifygen3.types.custom_configuration

        return {
            "Custom": capo_amplifygen3.types.custom_configuration._deserialize_json(
                data["Custom"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ResourceConfiguration: no recognized variant key")
