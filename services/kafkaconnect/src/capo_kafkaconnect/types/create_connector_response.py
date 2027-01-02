"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#CreateConnectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.connector_state


class CreateConnectorResponse(TypedDict, closed=True):
    connector_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) that Amazon assigned to the connector.</p>"""
    connector_name: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The name of the connector.</p>"""
    connector_state: NotRequired[
        "capo_kafkaconnect.types.connector_state.ConnectorState"
    ]
    """<p>The state of the connector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateConnectorResponse:
    out: CreateConnectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorArn") is not None:
        out["connector_arn"] = data["connectorArn"]
    if data.get("connectorName") is not None:
        out["connector_name"] = data["connectorName"]
    if data.get("connectorState") is not None:
        out["connector_state"] = data["connectorState"]
    return out
