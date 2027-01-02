"""Generated from Smithy shape ``com.amazonaws.appfabric#GetIngestionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appfabric.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appfabric.types.ingestion


class GetIngestionResponse(TypedDict, closed=True):
    ingestion: "capo_appfabric.types.ingestion.Ingestion"
    """<p>Contains information about an ingestion.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIngestionResponse:
    out: GetIngestionResponse = {}  # type: ignore[typeddict-item]
    if data.get("ingestion") is not None:
        import capo_appfabric.types.ingestion

        out["ingestion"] = capo_appfabric.types.ingestion._deserialize_json(
            data["ingestion"]
        )
    else:
        raise DeserializationError("GetIngestionResponse.ingestion required")
    return out
