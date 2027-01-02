"""Generated from Smithy shape ``com.amazonaws.macie2#Severity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.severity_description


class Severity(TypedDict, closed=True):
    description: NotRequired[
        "capo_macie2.types.severity_description.SeverityDescription"
    ]
    """<p>The qualitative representation of the finding's severity, ranging from Low (least severe) to High (most severe).</p>"""
    score: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The numerical representation of the finding's severity, ranging from 1 (least severe) to 3 (most severe).</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Severity:
    out: Severity = {}  # type: ignore[typeddict-item]
    if data.get("description") is not None:
        import capo_macie2.types.severity_description

        out["description"] = capo_macie2.types.severity_description._deserialize_json(
            data["description"]
        )
    if data.get("score") is not None:
        out["score"] = data["score"]
    return out
