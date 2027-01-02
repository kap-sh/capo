"""Generated from Smithy shape ``com.amazonaws.securityhub#DisableImportFindingsForProductRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DisableImportFindingsForProductRequest(TypedDict, closed=True):
    product_subscription_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the integrated product to disable the integration for.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DisableImportFindingsForProductRequest) -> dict:
    out: dict = {}
    return out
