"""Generated from Smithy shape ``com.amazonaws.securityhub#StandardsManagedBy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class StandardsManagedBy(TypedDict, closed=True):
    company: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>An identifier for the company that manages a specific security standard. For existing standards, the value is equal to <code>Amazon Web Services</code>.</p>"""
    product: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>An identifier for the product that manages a specific security standard. For existing standards, the value is equal to the Amazon Web Services service that manages the standard.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> StandardsManagedBy:
    out: StandardsManagedBy = {}  # type: ignore[typeddict-item]
    if data.get("Company") is not None:
        out["company"] = data["Company"]
    if data.get("Product") is not None:
        out["product"] = data["Product"]
    return out
