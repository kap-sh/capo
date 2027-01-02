"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#NetworkOriginConfiguration``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_accessanalyzer.errors import DeserializationError, SerializationError
from capo_accessanalyzer.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_accessanalyzer.types.internet_configuration
    import capo_accessanalyzer.types.vpc_configuration


class NetworkOriginConfigurationVpcConfigurationMember(TypedDict, closed=True):
    vpcConfiguration: "capo_accessanalyzer.types.vpc_configuration.VpcConfiguration"


class NetworkOriginConfigurationInternetConfigurationMember(TypedDict, closed=True):
    internetConfiguration: (
        "capo_accessanalyzer.types.internet_configuration.InternetConfiguration"
    )


NetworkOriginConfiguration: TypeAlias = (
    NetworkOriginConfigurationVpcConfigurationMember
    | NetworkOriginConfigurationInternetConfigurationMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkOriginConfiguration) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"NetworkOriginConfiguration: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "vpcConfiguration" in value:
        import capo_accessanalyzer.types.vpc_configuration

        return {
            "vpcConfiguration": capo_accessanalyzer.types.vpc_configuration._serialize_json(
                value["vpcConfiguration"]
            )
        }
    elif "internetConfiguration" in value:
        import capo_accessanalyzer.types.internet_configuration

        return {
            "internetConfiguration": capo_accessanalyzer.types.internet_configuration._serialize_json(
                value["internetConfiguration"]
            )
        }
    else:
        raise SerializationError("NetworkOriginConfiguration: no variant present")


def _deserialize_json(data: dict) -> NetworkOriginConfiguration:
    if data.get("vpcConfiguration") is not None:
        import capo_accessanalyzer.types.vpc_configuration

        return {
            "vpcConfiguration": capo_accessanalyzer.types.vpc_configuration._deserialize_json(
                data["vpcConfiguration"]
            )
        }
    elif data.get("internetConfiguration") is not None:
        import capo_accessanalyzer.types.internet_configuration

        return {
            "internetConfiguration": capo_accessanalyzer.types.internet_configuration._deserialize_json(
                data["internetConfiguration"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "NetworkOriginConfiguration: no recognized variant key"
        )
