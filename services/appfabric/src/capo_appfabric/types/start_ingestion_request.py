"""Generated from Smithy shape ``com.amazonaws.appfabric#StartIngestionRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appfabric.types.identifier


class StartIngestionRequest(TypedDict, closed=True):
    ingestion_identifier: "capo_appfabric.types.identifier.Identifier"
    """<p>The Amazon Resource Name (ARN) or Universal Unique Identifier (UUID) of the ingestion to use for the request.</p>"""
    app_bundle_identifier: "capo_appfabric.types.identifier.Identifier"
    """<p>The Amazon Resource Name (ARN) or Universal Unique Identifier (UUID) of the app bundle to use for the request.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: StartIngestionRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> StartIngestionRequest:
    out: StartIngestionRequest = {}  # type: ignore[typeddict-item]
    if data.get("ingestionIdentifier") is not None:
        out["ingestion_identifier"] = data["ingestionIdentifier"]
    else:
        out["ingestion_identifier"] = ""
    if data.get("appBundleIdentifier") is not None:
        out["app_bundle_identifier"] = data["appBundleIdentifier"]
    else:
        out["app_bundle_identifier"] = ""
    return out
