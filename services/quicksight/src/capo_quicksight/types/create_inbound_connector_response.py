"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateInboundConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.inbound_connector_status
    import capo_quicksight.types.status_code2


class CreateInboundConnectorResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    inbound_connector_id: "str"
    """<p>The ID of the inbound connector.</p>"""
    arn: "str"
    """<p>The ARN of the inbound connector.</p>"""
    tenant_url: "str"
    """<p>The endpoint URL that clients use to reach Quick Sight through the inbound connector.</p>"""
    inbound_connector_status: (
        "capo_quicksight.types.inbound_connector_status.InboundConnectorStatus"
    )
    """<p>The status of the inbound connector. A new connector is always <code>ENABLED</code>.</p>"""
    created_time: "datetime.datetime"
    """<p>The time when the inbound connector was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: CreateInboundConnectorResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    out["InboundConnectorId"] = value["inbound_connector_id"]
    out["Arn"] = value["arn"]
    out["TenantUrl"] = value["tenant_url"]
    import capo_quicksight.types.inbound_connector_status

    out["InboundConnectorStatus"] = (
        capo_quicksight.types.inbound_connector_status.serialize_json(
            value["inbound_connector_status"]
        )
    )
    import capo_quicksight.types._prelude.timestamp

    out["CreatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["created_time"]
    )
    return out


def deserialize_json(data: dict) -> CreateInboundConnectorResponse:
    out: CreateInboundConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("InboundConnectorId") is not None:
        out["inbound_connector_id"] = data["InboundConnectorId"]
    else:
        out["inbound_connector_id"] = ""
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("TenantUrl") is not None:
        out["tenant_url"] = data["TenantUrl"]
    else:
        out["tenant_url"] = ""
    if data.get("InboundConnectorStatus") is not None:
        import capo_quicksight.types.inbound_connector_status

        out["inbound_connector_status"] = (
            capo_quicksight.types.inbound_connector_status.deserialize_json(
                data["InboundConnectorStatus"]
            )
        )
    else:
        import typing

        out["inbound_connector_status"] = typing.cast(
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
    return out
