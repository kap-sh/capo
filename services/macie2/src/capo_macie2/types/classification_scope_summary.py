"""Generated from Smithy shape ``com.amazonaws.macie2#ClassificationScopeSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.classification_scope_id
    import capo_macie2.types.classification_scope_name


class ClassificationScopeSummary(TypedDict, closed=True):
    id: NotRequired["capo_macie2.types.classification_scope_id.ClassificationScopeId"]
    """<p>The unique identifier for the classification scope.</p>"""
    name: NotRequired[
        "capo_macie2.types.classification_scope_name.ClassificationScopeName"
    ]
    """<p>The name of the classification scope: automated-sensitive-data-discovery.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ClassificationScopeSummary:
    out: ClassificationScopeSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out
