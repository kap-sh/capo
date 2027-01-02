"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ConnectorOperationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__string
    import capo_kafkaconnect.types.__timestamp_iso8601
    import capo_kafkaconnect.types.connector_operation_state
    import capo_kafkaconnect.types.connector_operation_type


class ConnectorOperationSummary(TypedDict, closed=True):
    connector_operation_arn: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>The Amazon Resource Name (ARN) of the connector operation.</p>"""
    connector_operation_type: NotRequired[
        "capo_kafkaconnect.types.connector_operation_type.ConnectorOperationType"
    ]
    """<p>The type of connector operation performed.</p>"""
    connector_operation_state: NotRequired[
        "capo_kafkaconnect.types.connector_operation_state.ConnectorOperationState"
    ]
    """<p>The state of the connector operation.</p>"""
    creation_time: NotRequired[
        "capo_kafkaconnect.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when operation was created.</p>"""
    end_time: NotRequired[
        "capo_kafkaconnect.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The time when operation ended.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConnectorOperationSummary:
    out: ConnectorOperationSummary = {}  # type: ignore[typeddict-item]
    if data.get("connectorOperationArn") is not None:
        out["connector_operation_arn"] = data["connectorOperationArn"]
    if data.get("connectorOperationType") is not None:
        out["connector_operation_type"] = data["connectorOperationType"]
    if data.get("connectorOperationState") is not None:
        out["connector_operation_state"] = data["connectorOperationState"]
    if data.get("creationTime") is not None:
        import capo_kafkaconnect.types.__timestamp_iso8601

        out["creation_time"] = (
            capo_kafkaconnect.types.__timestamp_iso8601._deserialize_json(
                data["creationTime"]
            )
        )
    if data.get("endTime") is not None:
        import capo_kafkaconnect.types.__timestamp_iso8601

        out["end_time"] = capo_kafkaconnect.types.__timestamp_iso8601._deserialize_json(
            data["endTime"]
        )
    return out
