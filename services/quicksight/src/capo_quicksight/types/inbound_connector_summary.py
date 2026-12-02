"""Generated from Smithy shape ``com.amazonaws.quicksight#InboundConnectorSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_quicksight.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.arn
    import capo_quicksight.types.inbound_connector_config
    import capo_quicksight.types.inbound_connector_description
    import capo_quicksight.types.inbound_connector_status
    import capo_quicksight.types.resource_name
    import capo_quicksight.types.short_restrictive_resource_id


class InboundConnectorSummary(TypedDict, closed=True):
    inbound_connector_id: (
        "capo_quicksight.types.short_restrictive_resource_id.ShortRestrictiveResourceId"
    )
    """<p>The ID of the inbound connector.</p>"""
    arn: "capo_quicksight.types.arn.Arn"
    """<p>The ARN of the inbound connector.</p>"""
    name: "capo_quicksight.types.resource_name.ResourceName"
    """<p>The name of the inbound connector.</p>"""
    status: "capo_quicksight.types.inbound_connector_status.InboundConnectorStatus"
    """<p>The status of the inbound connector.</p>"""
    created_time: "datetime.datetime"
    """<p>The time when the inbound connector was created.</p>"""
    last_updated_time: "datetime.datetime"
    """<p>The time when the inbound connector was last updated.</p>"""
    tenant_url: "str"
    """<p>The endpoint URL that clients use to reach Quick Sight through the inbound connector.</p>"""
    inbound_connector_configuration: (
        "capo_quicksight.types.inbound_connector_config.InboundConnectorConfig"
    )
    """<p>The configuration of the inbound connector.</p>"""
    description: NotRequired[
        "capo_quicksight.types.inbound_connector_description.InboundConnectorDescription"
    ]
    """<p>The description of the inbound connector.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: InboundConnectorSummary) -> dict:
    out: dict = {}
    out["InboundConnectorId"] = value["inbound_connector_id"]
    out["Arn"] = value["arn"]
    out["Name"] = value["name"]
    import capo_quicksight.types.inbound_connector_status

    out["Status"] = capo_quicksight.types.inbound_connector_status.serialize_json(
        value["status"]
    )
    import capo_quicksight.types._prelude.timestamp

    out["CreatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_time"]
    )
    import capo_quicksight.types._prelude.timestamp

    out["LastUpdatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["last_updated_time"]
    )
    out["TenantUrl"] = value["tenant_url"]
    import capo_quicksight.types.inbound_connector_config

    out["InboundConnectorConfiguration"] = (
        capo_quicksight.types.inbound_connector_config.serialize_json(
            value["inbound_connector_configuration"]
        )
    )
    if "description" in value:
        out["Description"] = value["description"]
    return out


def deserialize_json(data: dict) -> InboundConnectorSummary:
    out: InboundConnectorSummary = {}  # type: ignore[typeddict-item]
    if data.get("InboundConnectorId") is not None:
        out["inbound_connector_id"] = data["InboundConnectorId"]
    else:
        out["inbound_connector_id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    else:
        out["name"] = ""
    if data.get("Status") is not None:
        import capo_quicksight.types.inbound_connector_status

        out["status"] = capo_quicksight.types.inbound_connector_status.deserialize_json(
            data["Status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_quicksight.types.inbound_connector_status.InboundConnectorStatus", ""
        )
    if data.get("CreatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["created_time"] = capo_quicksight.types._prelude.timestamp.deserialize_json(
            data["CreatedTime"]
        )
    else:
        import datetime

        out["created_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("LastUpdatedTime") is not None:
        import capo_quicksight.types._prelude.timestamp

        out["last_updated_time"] = (
            capo_quicksight.types._prelude.timestamp.deserialize_json(
                data["LastUpdatedTime"]
            )
        )
    else:
        import datetime

        out["last_updated_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("TenantUrl") is not None:
        out["tenant_url"] = data["TenantUrl"]
    else:
        out["tenant_url"] = ""
    if data.get("InboundConnectorConfiguration") is not None:
        import capo_quicksight.types.inbound_connector_config

        out["inbound_connector_configuration"] = (
            capo_quicksight.types.inbound_connector_config.deserialize_json(
                data["InboundConnectorConfiguration"]
            )
        )
    else:
        raise DeserializationError(
            "InboundConnectorSummary.inbound_connector_configuration required"
        )
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    return out
