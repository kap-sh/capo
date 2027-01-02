"""Generated from Smithy shape ``com.amazonaws.securityhub#EnableImportFindingsForProductResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class EnableImportFindingsForProductResponse(TypedDict, closed=True):
    product_subscription_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of your subscription to the product to enable integrations for.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EnableImportFindingsForProductResponse:
    out: EnableImportFindingsForProductResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProductSubscriptionArn") is not None:
        out["product_subscription_arn"] = data["ProductSubscriptionArn"]
    return out
