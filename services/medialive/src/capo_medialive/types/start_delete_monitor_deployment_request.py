"""Generated from Smithy shape ``com.amazonaws.medialive#StartDeleteMonitorDeploymentRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class StartDeleteMonitorDeploymentRequest(TypedDict, closed=True):
    identifier: "capo_medialive.types.__string.__string"
    """A signal map's identifier. Can be either be its id or current name."""


# --- restJson1 ser/de ---
def _serialize_json(value: StartDeleteMonitorDeploymentRequest) -> dict:
    out: dict = {}
    return out
