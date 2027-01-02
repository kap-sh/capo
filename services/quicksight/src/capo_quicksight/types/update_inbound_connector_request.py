"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateInboundConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.inbound_connector_config
    import capo_quicksight.types.inbound_connector_description
    import capo_quicksight.types.inbound_connector_status
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.short_restrictive_resource_id


class UpdateInboundConnectorRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    inbound_connector_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the inbound connector.</p>"""
    name: NotRequired["capo_quicksight.types.resource_name.ResourceName"]
    """<p>The new name of the inbound connector.</p>"""
    description: NotRequired[
        "capo_quicksight.types.inbound_connector_description.InboundConnectorDescription"
    ]
    """<p>The new description of the inbound connector.</p>"""
    inbound_connector_configuration: NotRequired[
        "capo_quicksight.types.inbound_connector_config.InboundConnectorConfig"
    ]
    """<p>The new configuration of the inbound connector. You can't change the <code>InboundConnectorType</code>.</p>"""
    inbound_connector_status: NotRequired[
        "capo_quicksight.types.inbound_connector_status.InboundConnectorStatus"
    ]
    """<p>The new status of the inbound connector.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateInboundConnectorRequest) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    if "inbound_connector_configuration" in value:
        import capo_quicksight.types.inbound_connector_config

        out["InboundConnectorConfiguration"] = (
            capo_quicksight.types.inbound_connector_config._serialize_json(
                value["inbound_connector_configuration"]
            )
        )
    if "inbound_connector_status" in value:
        import capo_quicksight.types.inbound_connector_status

        out["InboundConnectorStatus"] = (
            capo_quicksight.types.inbound_connector_status._serialize_json(
                value["inbound_connector_status"]
            )
        )
    return out
