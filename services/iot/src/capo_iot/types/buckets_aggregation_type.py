"""Generated from Smithy shape ``com.amazonaws.iot#BucketsAggregationType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.terms_aggregation


class BucketsAggregationType(TypedDict, closed=True):
    terms_aggregation: NotRequired["capo_iot.types.terms_aggregation.TermsAggregation"]
    """<p>Performs an aggregation that will return a list of buckets. The list of buckets is a ranked list of the number of occurrences of an aggregation field value.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: BucketsAggregationType) -> dict:
    out: dict = {}
    if "terms_aggregation" in value:
        import capo_iot.types.terms_aggregation

        out["termsAggregation"] = capo_iot.types.terms_aggregation._serialize_json(
            value["terms_aggregation"]
        )
    return out
