"""Generated from Smithy shape ``com.amazonaws.mediaconvert#ProbeResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconvert.types.__list_of_probe_result


class ProbeResponse(TypedDict, closed=True):
    probe_results: NotRequired[
        "capo_mediaconvert.types.__list_of_probe_result.__listOfProbeResult"
    ]
    """Probe results for your media file."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ProbeResponse:
    out: ProbeResponse = {}  # type: ignore[typeddict-item]
    if data.get("probeResults") is not None:
        import capo_mediaconvert.types.__list_of_probe_result

        out["probe_results"] = (
            capo_mediaconvert.types.__list_of_probe_result._deserialize_json(
                data["probeResults"]
            )
        )
    return out
