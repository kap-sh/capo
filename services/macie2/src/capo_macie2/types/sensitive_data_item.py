"""Generated from Smithy shape ``com.amazonaws.macie2#SensitiveDataItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_macie2.types.__long
    import capo_macie2.types.default_detections
    import capo_macie2.types.sensitive_data_item_category


class SensitiveDataItem(TypedDict, closed=True):
    category: NotRequired[
        "capo_macie2.types.sensitive_data_item_category.SensitiveDataItemCategory"
    ]
    """<p>The category of sensitive data that was detected. For example: CREDENTIALS, for credentials data such as private keys or Amazon Web Services secret access keys; FINANCIAL_INFORMATION, for financial data such as credit card numbers; or, PERSONAL_INFORMATION, for personal health information, such as health insurance identification numbers, or personally identifiable information, such as passport numbers.</p>"""
    detections: NotRequired["capo_macie2.types.default_detections.DefaultDetections"]
    """<p>An array of objects, one for each type of sensitive data that was detected. Each object reports the number of occurrences of a specific type of sensitive data that was detected, and the location of up to 15 of those occurrences.</p>"""
    total_count: NotRequired["capo_macie2.types.__long.__long"]
    """<p>The total number of occurrences of the sensitive data that was detected.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SensitiveDataItem:
    out: SensitiveDataItem = {}  # type: ignore[typeddict-item]
    if data.get("category") is not None:
        import capo_macie2.types.sensitive_data_item_category

        out["category"] = (
            capo_macie2.types.sensitive_data_item_category._deserialize_json(
                data["category"]
            )
        )
    if data.get("detections") is not None:
        import capo_macie2.types.default_detections

        out["detections"] = capo_macie2.types.default_detections._deserialize_json(
            data["detections"]
        )
    if data.get("totalCount") is not None:
        out["total_count"] = data["totalCount"]
    return out
