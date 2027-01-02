"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#StartBatchDeleteConfigurationTaskRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.configuration_id_list
    import capo_application_discovery_service.types.deletion_configuration_item_type


class StartBatchDeleteConfigurationTaskRequest(TypedDict, closed=True):
    configuration_type: "capo_application_discovery_service.types.deletion_configuration_item_type.DeletionConfigurationItemType"
    """<p> The type of configuration item to delete. Supported types are: SERVER. </p>"""
    configuration_ids: "capo_application_discovery_service.types.configuration_id_list.ConfigurationIdList"
    """<p> The list of configuration IDs that will be deleted by the task. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StartBatchDeleteConfigurationTaskRequest) -> dict:
    out: dict = {}
    import capo_application_discovery_service.types.deletion_configuration_item_type

    out["configurationType"] = (
        capo_application_discovery_service.types.deletion_configuration_item_type._serialize_aws_json_1_1(
            value["configuration_type"]
        )
    )
    import capo_application_discovery_service.types.configuration_id_list

    out["configurationIds"] = (
        capo_application_discovery_service.types.configuration_id_list._serialize_aws_json_1_1(
            value["configuration_ids"]
        )
    )
    return out
