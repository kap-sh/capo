"""Generated from Smithy shape ``com.amazonaws.dsql#RecoveryDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_dsql.types.recovery_period_in_days


class RecoveryDetails(TypedDict, closed=True):
    earliest_recoverable_time: NotRequired["datetime.datetime"]
    """<p>The earliest point in time that you can recover the cluster to. Absent when <code>recoveryPeriodInDays</code> is 0, and absent until the cluster first becomes <code>ACTIVE</code>.</p>"""
    recovery_period_in_days: (
        "capo_dsql.types.recovery_period_in_days.RecoveryPeriodInDays"
    )
    """<p>The number of days that you can recover the cluster to an earlier point in time. A value of 0 means that the cluster is opted out of point-in-time recovery.</p>"""
    recoverable_until: NotRequired["datetime.datetime"]
    """<p>The time until which you can restore a deleted cluster: its deletion time plus its recovery period. After this time, Aurora DSQL permanently deletes the cluster. Present only when the status is <code>DELETING</code> or <code>DELETED</code> and the cluster can still be recovered.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: RecoveryDetails) -> dict:
    out: dict = {}
    if "earliest_recoverable_time" in value:
        import capo_dsql.types._prelude.timestamp

        out["earliestRecoverableTime"] = (
            capo_dsql.types._prelude.timestamp.serialize_json(
                value["earliest_recoverable_time"]
            )
        )
    out["recoveryPeriodInDays"] = value["recovery_period_in_days"]
    if "recoverable_until" in value:
        import capo_dsql.types._prelude.timestamp

        out["recoverableUntil"] = capo_dsql.types._prelude.timestamp.serialize_json(
            value["recoverable_until"]
        )
    return out


def deserialize_json(data: dict) -> RecoveryDetails:
    out: RecoveryDetails = {}  # type: ignore[typeddict-item]
    if data.get("earliestRecoverableTime") is not None:
        import capo_dsql.types._prelude.timestamp

        out["earliest_recoverable_time"] = (
            capo_dsql.types._prelude.timestamp.deserialize_json(
                data["earliestRecoverableTime"]
            )
        )
    if data.get("recoveryPeriodInDays") is not None:
        out["recovery_period_in_days"] = data["recoveryPeriodInDays"]
    else:
        out["recovery_period_in_days"] = 0
    if data.get("recoverableUntil") is not None:
        import capo_dsql.types._prelude.timestamp

        out["recoverable_until"] = capo_dsql.types._prelude.timestamp.deserialize_json(
            data["recoverableUntil"]
        )
    return out
