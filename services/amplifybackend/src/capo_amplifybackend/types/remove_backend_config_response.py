"""Generated from Smithy shape ``com.amazonaws.amplifybackend#RemoveBackendConfigResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifybackend.types.__string


class RemoveBackendConfigResponse(TypedDict, closed=True):
    error: NotRequired["capo_amplifybackend.types.__string.__string"]
    """<p>If the request fails, this error is returned.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RemoveBackendConfigResponse:
    out: RemoveBackendConfigResponse = {}  # type: ignore[typeddict-item]
    if data.get("error") is not None:
        out["error"] = data["error"]
    return out
