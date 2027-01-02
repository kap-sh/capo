"""Generated from Smithy shape ``com.amazonaws.securityhub#SensitiveDataDetections``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.long
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.occurrences


class SensitiveDataDetections(TypedDict, closed=True):
    count: NotRequired["capo_securityhub.types.long.Long"]
    """<p>The total number of occurrences of sensitive data that were detected.</p>"""
    type: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The type of sensitive data that was detected. For example, the type might indicate that the data is an email address.</p>"""
    occurrences: NotRequired["capo_securityhub.types.occurrences.Occurrences"]
    """<p>Details about the sensitive data that was detected.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SensitiveDataDetections) -> dict:
    out: dict = {}
    if "count" in value:
        out["Count"] = value["count"]
    if "type" in value:
        out["Type"] = value["type"]
    if "occurrences" in value:
        import capo_securityhub.types.occurrences

        out["Occurrences"] = capo_securityhub.types.occurrences._serialize_json(
            value["occurrences"]
        )
    return out


def _deserialize_json(data: dict) -> SensitiveDataDetections:
    out: SensitiveDataDetections = {}  # type: ignore[typeddict-item]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Occurrences") is not None:
        import capo_securityhub.types.occurrences

        out["occurrences"] = capo_securityhub.types.occurrences._deserialize_json(
            data["Occurrences"]
        )
    return out
