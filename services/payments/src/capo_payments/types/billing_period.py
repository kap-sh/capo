"""Generated from Smithy shape ``com.amazonaws.payments#BillingPeriod``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime


class BillingPeriod(TypedDict, closed=True):
    start_date: "datetime.datetime"
    """<p>The first day of the billing period, inclusive, as the timestamp of 00:00:00 UTC on that day.</p>"""
    end_date: "datetime.datetime"
    """<p>The day after the last day of the billing period, exclusive, as the timestamp of 00:00:00 UTC on that day. A calendar month runs from the first of the month to the first of the next month.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> BillingPeriod:
    out: BillingPeriod = {}  # type: ignore[typeddict-item]
    if data.get("startDate") is not None:
        import capo_payments.types._prelude.timestamp

        out["start_date"] = (
            capo_payments.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["startDate"]
            )
        )
    else:
        import datetime

        out["start_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("endDate") is not None:
        import capo_payments.types._prelude.timestamp

        out["end_date"] = (
            capo_payments.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["endDate"]
            )
        )
    else:
        import datetime

        out["end_date"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
