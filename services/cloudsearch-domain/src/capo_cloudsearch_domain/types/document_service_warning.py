"""Generated from Smithy shape ``com.amazonaws.cloudsearchdomain#DocumentServiceWarning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudsearch_domain.types.string


class DocumentServiceWarning(TypedDict, closed=True):
    message: NotRequired["capo_cloudsearch_domain.types.string.String"]
    """<p>The description for a warning returned by the document service.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DocumentServiceWarning:
    out: DocumentServiceWarning = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
