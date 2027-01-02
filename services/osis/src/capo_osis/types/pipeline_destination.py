"""Generated from Smithy shape ``com.amazonaws.osis#PipelineDestination``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_osis.types.string


class PipelineDestination(TypedDict, closed=True):
    service_name: NotRequired["capo_osis.types.string.String"]
    """<p>The name of the service receiving data from the pipeline.</p>"""
    endpoint: NotRequired["capo_osis.types.string.String"]
    """<p>The endpoint receiving data from the pipeline.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PipelineDestination:
    out: PipelineDestination = {}  # type: ignore[typeddict-item]
    if data.get("ServiceName") is not None:
        out["service_name"] = data["ServiceName"]
    if data.get("Endpoint") is not None:
        out["endpoint"] = data["Endpoint"]
    return out
