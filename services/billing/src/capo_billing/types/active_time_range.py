"""Generated from Smithy shape ``com.amazonaws.billing#ActiveTimeRange``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime


class ActiveTimeRange(TypedDict, closed=True):
    active_after_inclusive: "datetime.datetime"
    """<p>The inclusive time range start date.</p>"""
    active_before_inclusive: "datetime.datetime"
    """<p> The inclusive time range end date. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ActiveTimeRange) -> dict:
    out: dict = {}
    import capo_billing.types._prelude.timestamp

    out["activeAfterInclusive"] = (
        capo_billing.types._prelude.timestamp._serialize_aws_json_1_0(
            value["active_after_inclusive"]
        )
    )
    import capo_billing.types._prelude.timestamp

    out["activeBeforeInclusive"] = (
        capo_billing.types._prelude.timestamp._serialize_aws_json_1_0(
            value["active_before_inclusive"]
        )
    )
    return out
