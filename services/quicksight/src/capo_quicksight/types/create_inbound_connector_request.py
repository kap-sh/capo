"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateInboundConnectorRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.inbound_connector_config
    import capo_quicksight.types.inbound_connector_description
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.short_restrictive_resource_id
    import capo_quicksight.types.tag_list


class CreateInboundConnectorRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the Quick Sight account.</p>"""
    inbound_connector_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID for the inbound connector. This ID is unique per Amazon Web Services Region for each Amazon Web Services account.</p> <p>For a <code>QUICK_DESKTOP</code> inbound connector, the ID must be <code>ibc-desktop-</code> followed by your Amazon Web Services account ID and the Region that you call, separated by a hyphen. For example, <code>ibc-desktop-111122223333-us-east-1</code>. Quick Sight reserves IDs that start with <code>ibc-desktop-</code> for <code>QUICK_DESKTOP</code> inbound connectors.</p>"""
    name: "capo_quicksight.types.resource_name.ResourceName"
    """<p>The name of the inbound connector.</p>"""
    description: NotRequired[
        "capo_quicksight.types.inbound_connector_description.InboundConnectorDescription"
    ]
    """<p>The description of the inbound connector.</p>"""
    inbound_connector_configuration: (
        "capo_quicksight.types.inbound_connector_config.InboundConnectorConfig"
    )
    """<p>The configuration of the inbound connector.</p>"""
    tags: NotRequired["capo_quicksight.types.tag_list.TagList"]
    """<p>The tags to assign to the inbound connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateInboundConnectorRequest) -> dict:
    out: dict = {}
    out["InboundConnectorId"] = value["inbound_connector_id"]
    out["Name"] = value["name"]
    if "description" in value:
        out["Description"] = value["description"]
    import capo_quicksight.types.inbound_connector_config

    out["InboundConnectorConfiguration"] = (
        capo_quicksight.types.inbound_connector_config.serialize_json(
            value["inbound_connector_configuration"]
        )
    )
    if "tags" in value:
        import capo_quicksight.types.tag_list

        out["Tags"] = capo_quicksight.types.tag_list.serialize_json(value["tags"])
    return out


def deserialize_json(data: dict) -> CreateInboundConnectorRequest:
    out: CreateInboundConnectorRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("InboundConnectorId") is not None:
        out["inbound_connector_id"] = data["InboundConnectorId"]
    else:
        out["inbound_connector_id"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("InboundConnectorConfiguration") is not None:
        import capo_quicksight.types.inbound_connector_config

        out["inbound_connector_configuration"] = (
            capo_quicksight.types.inbound_connector_config.deserialize_json(
                data["InboundConnectorConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "CreateInboundConnectorRequest.inbound_connector_configuration required"
        )
    if data.get("Tags") is not None:
        import capo_quicksight.types.tag_list

        out["tags"] = capo_quicksight.types.tag_list.deserialize_json(data["Tags"])
    return out
