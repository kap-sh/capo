"""Generated from Smithy shape ``com.amazonaws.cloudwatchlogs#ResourceConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatch_logs.errors import SerializationError
from capo_cloudwatch_logs.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatch_logs.types.open_search_resource_config


class ResourceConfigOpenSearchResourceConfigMember(TypedDict, closed=True):
    openSearchResourceConfig: "capo_cloudwatch_logs.types.open_search_resource_config.OpenSearchResourceConfig"


ResourceConfig: TypeAlias = (
    ResourceConfigOpenSearchResourceConfigMember | UnknownUnionMember
)


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ResourceConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ResourceConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "openSearchResourceConfig" in value:
        import capo_cloudwatch_logs.types.open_search_resource_config

        return {
            "openSearchResourceConfig": capo_cloudwatch_logs.types.open_search_resource_config._serialize_aws_json_1_1(
                value["openSearchResourceConfig"]
            )
        }
    else:
        raise SerializationError("ResourceConfig: no variant present")
