"""Generated from Smithy shape ``com.amazonaws.novaact#ListModelsRequest``."""

from typing_extensions import TypedDict


class ListModelsRequest(TypedDict, closed=True):
    client_compatibility_version: "int"
    """<p>The client compatibility version to filter models by compatibility.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListModelsRequest) -> dict:
    out: dict = {}
    return out
