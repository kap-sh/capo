"""Generated from Smithy shape ``com.amazonaws.securityhub#DeleteAggregatorV2Request``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class DeleteAggregatorV2Request(TypedDict, closed=True):
    aggregator_v2_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the Aggregator V2.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeleteAggregatorV2Request) -> dict:
    out: dict = {}
    return out
