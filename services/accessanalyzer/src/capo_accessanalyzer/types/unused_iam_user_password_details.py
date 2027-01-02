"""Generated from Smithy shape ``com.amazonaws.accessanalyzer#UnusedIamUserPasswordDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_accessanalyzer.types.timestamp


class UnusedIamUserPasswordDetails(TypedDict, closed=True):
    last_accessed: NotRequired["capo_accessanalyzer.types.timestamp.Timestamp"]
    """<p>The time at which the password was last accessed.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UnusedIamUserPasswordDetails:
    out: UnusedIamUserPasswordDetails = {}  # type: ignore[typeddict-item]
    if data.get("lastAccessed") is not None:
        import capo_accessanalyzer.types.timestamp

        out["last_accessed"] = capo_accessanalyzer.types.timestamp._deserialize_json(
            data["lastAccessed"]
        )
    return out
