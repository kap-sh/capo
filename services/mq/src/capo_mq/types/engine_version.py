"""Generated from Smithy shape ``com.amazonaws.mq#EngineVersion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string


class EngineVersion(TypedDict, closed=True):
    name: NotRequired["capo_mq.types.__string.__string"]
    """<p>Id for the version.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EngineVersion:
    out: EngineVersion = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
