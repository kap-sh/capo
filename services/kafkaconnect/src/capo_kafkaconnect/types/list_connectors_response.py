"""Generated from Smithy shape ``com.amazonaws.kafkaconnect#ListConnectorsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafkaconnect.types.__list_of_connector_summary
    import capo_kafkaconnect.types.__string


class ListConnectorsResponse(TypedDict, closed=True):
    connectors: NotRequired[
        "capo_kafkaconnect.types.__list_of_connector_summary.__listOfConnectorSummary"
    ]
    """<p>An array of connector descriptions.</p>"""
    next_token: NotRequired["capo_kafkaconnect.types.__string.__string"]
    """<p>If the response of a ListConnectors operation is truncated, it will include a NextToken. Send this NextToken in a subsequent request to continue listing from where it left off.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConnectorsResponse:
    out: ListConnectorsResponse = {}  # type: ignore[typeddict-item]
    if data.get("connectors") is not None:
        import capo_kafkaconnect.types.__list_of_connector_summary

        out["connectors"] = (
            capo_kafkaconnect.types.__list_of_connector_summary._deserialize_json(
                data["connectors"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
