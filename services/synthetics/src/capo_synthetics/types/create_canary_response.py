"""Generated from Smithy shape ``com.amazonaws.synthetics#CreateCanaryResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_synthetics.types.canary


class CreateCanaryResponse(TypedDict, closed=True):
    canary: NotRequired["capo_synthetics.types.canary.Canary"]
    """<p>The full details about the canary you have created.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateCanaryResponse:
    out: CreateCanaryResponse = {}  # type: ignore[typeddict-item]
    if data.get("Canary") is not None:
        import capo_synthetics.types.canary

        out["canary"] = capo_synthetics.types.canary._deserialize_json(data["Canary"])
    return out
