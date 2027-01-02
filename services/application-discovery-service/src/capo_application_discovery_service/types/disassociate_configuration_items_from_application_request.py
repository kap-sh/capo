"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#DisassociateConfigurationItemsFromApplicationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.application_id
    import capo_application_discovery_service.types.configuration_id_list


class DisassociateConfigurationItemsFromApplicationRequest(TypedDict, closed=True):
    application_configuration_id: (
        "capo_application_discovery_service.types.application_id.ApplicationId"
    )
    """<p>Configuration ID of an application from which each item is disassociated.</p>"""
    configuration_ids: "capo_application_discovery_service.types.configuration_id_list.ConfigurationIdList"
    """<p>Configuration ID of each item to be disassociated from an application.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(
    value: DisassociateConfigurationItemsFromApplicationRequest,
) -> dict:
    out: dict = {}
    out["applicationConfigurationId"] = value["application_configuration_id"]
    import capo_application_discovery_service.types.configuration_id_list

    out["configurationIds"] = (
        capo_application_discovery_service.types.configuration_id_list._serialize_aws_json_1_1(
            value["configuration_ids"]
        )
    )
    return out
