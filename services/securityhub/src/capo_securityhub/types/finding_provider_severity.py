"""Generated from Smithy shape ``com.amazonaws.securityhub#FindingProviderSeverity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.severity_label


class FindingProviderSeverity(TypedDict, closed=True):
    label: NotRequired["capo_securityhub.types.severity_label.SeverityLabel"]
    """<p>The severity label assigned to the finding by the finding provider.</p>"""
    original: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The finding provider's original value for the severity.</p> <p>Length Constraints: Minimum length of 1. Maximum length of 64.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FindingProviderSeverity) -> dict:
    out: dict = {}
    if "label" in value:
        import capo_securityhub.types.severity_label

        out["Label"] = capo_securityhub.types.severity_label._serialize_json(
            value["label"]
        )
    if "original" in value:
        out["Original"] = value["original"]
    return out


def _deserialize_json(data: dict) -> FindingProviderSeverity:
    out: FindingProviderSeverity = {}  # type: ignore[typeddict-item]
    if data.get("Label") is not None:
        import capo_securityhub.types.severity_label

        out["label"] = capo_securityhub.types.severity_label._deserialize_json(
            data["Label"]
        )
    if data.get("Original") is not None:
        out["original"] = data["Original"]
    return out
