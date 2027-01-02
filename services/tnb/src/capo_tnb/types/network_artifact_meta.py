"""Generated from Smithy shape ``com.amazonaws.tnb#NetworkArtifactMeta``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_tnb.types.override_list


class NetworkArtifactMeta(TypedDict, closed=True):
    overrides: NotRequired["capo_tnb.types.override_list.OverrideList"]
    """<p>Lists network package overrides.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> NetworkArtifactMeta:
    out: NetworkArtifactMeta = {}  # type: ignore[typeddict-item]
    if data.get("overrides") is not None:
        import capo_tnb.types.override_list

        out["overrides"] = capo_tnb.types.override_list._deserialize_json(
            data["overrides"]
        )
    return out
