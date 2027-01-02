"""Generated from Smithy shape ``com.amazonaws.macie2#TagCriterionPairForJob``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__string


class TagCriterionPairForJob(TypedDict, closed=True):
    key: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The value for the tag key to use in the condition.</p>"""
    value: NotRequired["capo_macie2.types.__string.__string"]
    """<p>The tag value to use in the condition.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TagCriterionPairForJob) -> dict:
    out: dict = {}
    if "key" in value:
        out["key"] = value["key"]
    if "value" in value:
        out["value"] = value["value"]
    return out


def _deserialize_json(data: dict) -> TagCriterionPairForJob:
    out: TagCriterionPairForJob = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        out["key"] = data["key"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out
