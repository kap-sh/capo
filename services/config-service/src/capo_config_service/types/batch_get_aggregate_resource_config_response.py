"""Generated from Smithy shape ``com.amazonaws.configservice#BatchGetAggregateResourceConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.base_configuration_items
    import capo_config_service.types.unprocessed_resource_identifier_list


class BatchGetAggregateResourceConfigResponse(TypedDict, closed=True):
    base_configuration_items: NotRequired[
        "capo_config_service.types.base_configuration_items.BaseConfigurationItems"
    ]
    """<p>A list that contains the current configuration of one or more resources.</p>"""
    unprocessed_resource_identifiers: NotRequired[
        "capo_config_service.types.unprocessed_resource_identifier_list.UnprocessedResourceIdentifierList"
    ]
    """<p>A list of resource identifiers that were not processed with current scope. The list is empty if all the resources are processed.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchGetAggregateResourceConfigResponse:
    out: BatchGetAggregateResourceConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("BaseConfigurationItems") is not None:
        import capo_config_service.types.base_configuration_items

        out["base_configuration_items"] = (
            capo_config_service.types.base_configuration_items._deserialize_aws_json_1_1(
                data["BaseConfigurationItems"]
            )
        )
    if data.get("UnprocessedResourceIdentifiers") is not None:
        import capo_config_service.types.unprocessed_resource_identifier_list

        out["unprocessed_resource_identifiers"] = (
            capo_config_service.types.unprocessed_resource_identifier_list._deserialize_aws_json_1_1(
                data["UnprocessedResourceIdentifiers"]
            )
        )
    return out
