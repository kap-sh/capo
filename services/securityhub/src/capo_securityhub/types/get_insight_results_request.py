"""Generated from Smithy shape ``com.amazonaws.securityhub#GetInsightResultsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class GetInsightResultsRequest(TypedDict, closed=True):
    insight_arn: "capo_securityhub.types.non_empty_string.NonEmptyString"
    """<p>The ARN of the insight for which to return results.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: GetInsightResultsRequest) -> dict:
    out: dict = {}
    return out
