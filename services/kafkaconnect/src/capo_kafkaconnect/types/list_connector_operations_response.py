"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ListConnectorOperationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__list_of_connector_operation_summary
    import capo_kafkaconnect.types.__string


class ListConnectorOperationsResponse(TypedDict, closed=True):
    connector_operations: NotRequired[
        "capo_kafkaconnect.types.__list_of_connector_operation_summary.__listOfConnectorOperationSummary"
    ]
    """<p>An array of connector operation descriptions.</p>"""
    next_token: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>If the response is truncated, it includes a NextToken. Send this NextToken in a subsequent request to continue listing from where it left off.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorOperationsResponse:
    out: ListConnectorOperationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectorOperations") is not None:
        import capo_kafkaconnect.types.__list_of_connector_operation_summary

        out["connector_operations"] = (
            capo_kafkaconnect.types.__list_of_connector_operation_summary._deserialize_json(
                data["connectorOperations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
