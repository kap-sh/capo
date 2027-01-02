"""Generated from Smithy shape ``com.amazonaws.securityhub#RelatedFinding``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class RelatedFinding(TypedDict, closed=True):
    product_arn: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The ARN of the product that generated a related finding.</p>"""
    id: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The product-generated identifier for a related finding.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RelatedFinding) -> dict:
    out: dict = {}
    if "product_arn" in value:
        out["ProductArn"] = value["product_arn"]
    if "id" in value:
        out["Id"] = value["id"]
    return out


def _deserialize_json(data: dict) -> RelatedFinding:
    out: RelatedFinding = {}  # type: ignore[typeddict-item]
    if data.get("ProductArn") is not None:
        out["product_arn"] = data["ProductArn"]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    return out
