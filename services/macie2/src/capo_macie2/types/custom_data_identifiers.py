"""Generated from Smithy shape ``com.amazonaws.macie2#CustomDataIdentifiers``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.custom_detections


class CustomDataIdentifiers(TypedDict, closed=True):
    detections: NotRequired["capo_macie2.types.custom_detections.CustomDetections"]
    """<p>The custom data identifiers that detected the data, and the number of occurrences of the data that each identifier detected.</p>"""
    total_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of occurrences of the data that was detected by the custom data identifiers and produced the finding.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomDataIdentifiers:
    out: CustomDataIdentifiers = {}  # type: ignore[typeddict-item]
    if data.get("detections") is not None:
        import capo_macie2.types.custom_detections

        out["detections"] = capo_macie2.types.custom_detections._deserialize_json(
            data["detections"]
        )
    if data.get("totalCount") is not None:
        out["total_count"] = data["totalCount"]
    return out
