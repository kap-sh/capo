"""Generated from Smithy shape ``com.amazonaws.quicksight#UpdateInboundConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_quicksight.types.inbound_connector_status
    import capo_quicksight.types.status_code2


class UpdateInboundConnectorResponse(TypedDict, closed=True):
    status: "capo_quicksight.types.status_code2.StatusCode2"
    """<p>The HTTP status of the request.</p>"""
    request_id: "str"
    """<p>The Amazon Web Services request ID for this operation.</p>"""
    inbound_connector_id: "str"
    """<p>The ID of the inbound connector.</p>"""
    arn: "str"
    """<p>The ARN of the inbound connector.</p>"""
    inbound_connector_status: (
        "capo_quicksight.types.inbound_connector_status.InboundConnectorStatus"
    )
    """<p>The status of the inbound connector.</p>"""
    last_updated_time: "datetime.datetime"
    """<p>The time when the inbound connector was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateInboundConnectorResponse) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    out["InboundConnectorId"] = value["inbound_connector_id"]
    out["Arn"] = value["arn"]
    import capo_quicksight.types.inbound_connector_status

    out["InboundConnectorStatus"] = (
        capo_quicksight.types.inbound_connector_status.serialize_json(
            value["inbound_connector_status"]
        )
    )
    import capo_quicksight.types._prelude.timestamp

    out["LastUpdatedTime"] = capo_quicksight.types._prelude.timestamp.serialize_json(
        value["last_updated_time"]
    )
    return out


def deserialize_json(data: dict) -> UpdateInboundConnectorResponse:
    out: UpdateInboundConnectorResponse = {}  # type: ignore[typeddict-item]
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
    return out
