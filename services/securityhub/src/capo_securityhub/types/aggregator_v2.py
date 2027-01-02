"""Generated from Smithy shape ``com.amazonaws.securityhub#AggregatorV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AggregatorV2(TypedDict, closed=True):
    aggregator_v2_arn: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p>The ARN of the aggregatorV2.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AggregatorV2:
    out: AggregatorV2 = {}  # type: ignore[typeddict-item]
    if data.get("AggregatorV2Arn") is not None:
        out["aggregator_v2_arn"] = data["AggregatorV2Arn"]
    return out
