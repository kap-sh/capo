"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#FilterTimestamp``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime


class FilterTimestamp(TypedDict, closed=True):
    after_timestamp: NotRequired["datetime.datetime"]
    """<p> Include results after this timestamp. </p>"""
    before_timestamp: NotRequired["datetime.datetime"]
    """<p> Include results before this timestamp. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: FilterTimestamp) -> dict:
    out: dict = {}
    if "after_timestamp" in value:
        import capo_bcm_pricing_calculator.types._prelude.timestamp

        out["afterTimestamp"] = (
            capo_bcm_pricing_calculator.types._prelude.timestamp._serialize_aws_json_1_0(
                value["after_timestamp"]
            )
        )
    if "before_timestamp" in value:
        import capo_bcm_pricing_calculator.types._prelude.timestamp

        out["beforeTimestamp"] = (
            capo_bcm_pricing_calculator.types._prelude.timestamp._serialize_aws_json_1_0(
                value["before_timestamp"]
            )
        )
    return out
