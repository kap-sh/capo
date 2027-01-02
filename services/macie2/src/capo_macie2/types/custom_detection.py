"""Generated from Smithy shape ``com.amazonaws.macie2#CustomDetection``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.__string
    import capo_macie2.types.occurrences


class CustomDetection(TypedDict, closed=True):
    arn: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The unique identifier for the custom data identifier.</p>"""
    count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of occurrences of the sensitive data that the custom data identifier detected.</p>"""
    name: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The name of the custom data identifier.</p>"""
    occurrences: NotRequired["capo_macie2.types.occurrences.Occurrences"]
    """<p>The location of 1-15 occurrences of the sensitive data that the custom data identifier detected. A finding includes location data for a maximum of 15 occurrences of sensitive data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CustomDetection:
    out: CustomDetection = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    if data.get("count") is not None:
        out["count"] = data["count"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("occurrences") is not None:
        import capo_macie2.types.occurrences

        out["occurrences"] = capo_macie2.types.occurrences._deserialize_json(
            data["occurrences"]
        )
    return out
