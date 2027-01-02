"""Generated from Smithy shape ``com.amazonaws.appfabric#GetIngestionDestinationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appfabric.types.ingestion_destination


class GetIngestionDestinationResponse(TypedDict, closed=True):
    ingestion_destination: (
        "capo_appfabric.types.ingestion_destination.IngestionDestination"
    )
    """<p>Contains information about an ingestion destination.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIngestionDestinationResponse:
    out: GetIngestionDestinationResponse = {}  # type: ignore[typeddict-item]
    if data.get("ingestionDestination") is not None:
        import capo_appfabric.types.ingestion_destination

        out["ingestion_destination"] = (
            capo_appfabric.types.ingestion_destination._deserialize_json(
                data["ingestionDestination"]
            )
        )
    else:
        raise DeserializationError(
            "GetIngestionDestinationResponse.ingestion_destination required"
        )
    return out
