"""Generated from Smithy shape ``com.amazonaws.configservice#BatchGetResourceConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.base_configuration_items
    import capo_config_service.types.resource_keys


class BatchGetResourceConfigResponse(TypedDict, closed=True):
    base_configuration_items: NotRequired[
        "capo_config_service.types.base_configuration_items.BaseConfigurationItems"
    ]
    """<p>A list that contains the current configuration of one or more resources.</p>"""
    unprocessed_resource_keys: NotRequired[
        "capo_config_service.types.resource_keys.ResourceKeys"
    ]
    """<p>A list of resource keys that were not processed with the current response. The unprocessesResourceKeys value is in the same form as ResourceKeys, so the value can be directly provided to a subsequent BatchGetResourceConfig operation. If there are no unprocessed resource keys, the response contains an empty unprocessedResourceKeys list. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetResourceConfigResponse:
    out: BatchGetResourceConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("baseConfigurationItems") is not None:
        import capo_config_service.types.base_configuration_items

        out["base_configuration_items"] = (
            capo_config_service.types.base_configuration_items._deserialize_aws_json_1_1(
                data["baseConfigurationItems"]
            )
        )
    if data.get("unprocessedResourceKeys") is not None:
        import capo_config_service.types.resource_keys

        out["unprocessed_resource_keys"] = (
            capo_config_service.types.resource_keys._deserialize_aws_json_1_1(
                data["unprocessedResourceKeys"]
            )
        )
    return out
