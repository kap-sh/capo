"""Generated from Smithy shape ``com.amazonaws.securityhub#ClassificationStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class ClassificationStatus(TypedDict, closed=True):
    code: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The code that represents the status of the sensitive data detection.</p>"""
    reason: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>A longer description of the current status of the sensitive data detection.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ClassificationStatus) -> dict:
    out: dict = {}
    if "code" in value:
        out["Code"] = value["code"]
    if "reason" in value:
        out["Reason"] = value["reason"]
    return out


def _deserialize_json(data: dict) -> ClassificationStatus:
    out: ClassificationStatus = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    if data.get("Reason") is not None:
        out["reason"] = data["Reason"]
    return out
