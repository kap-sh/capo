"""Generated from Smithy shape ``com.amazonaws.elastictranscoder#Clip``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_transcoder.types.time_span


class Clip(TypedDict, closed=True):
    time_span: NotRequired["capo_elastic_transcoder.types.time_span.TimeSpan"]
    """<p>Settings that determine when a clip begins and how long it lasts.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Clip) -> dict:
    out: dict = {}
    if "time_span" in value:
        import capo_elastic_transcoder.types.time_span

        out["TimeSpan"] = capo_elastic_transcoder.types.time_span._serialize_json(
            value["time_span"]
        )
    return out


def _deserialize_json(data: dict) -> Clip:
    out: Clip = {}  # type: ignore[typeddict-item]
    if data.get("TimeSpan") is not None:
        import capo_elastic_transcoder.types.time_span

        out["time_span"] = capo_elastic_transcoder.types.time_span._deserialize_json(
            data["TimeSpan"]
        )
    return out
