"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SliPeriods``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_rule_query
    import capo_cloudwatchomni.types.sli_period_condition


class SliPeriods(TypedDict, closed=True):
    period_minutes: NotRequired["int"]
    """The length of each period in minutes, aligned to the clock: 1 or 5. Defaults to 1. The error budget is counted in periods."""
    query: "capo_cloudwatchomni.types.alert_rule_query.AlertRuleQuery"
    """Query for the per-period value, such as a p99 latency or a success ratio, evaluated once per period over that period's data only."""
    good: NotRequired[
        "capo_cloudwatchomni.types.sli_period_condition.SliPeriodCondition"
    ]
    """A period is good when its value meets this condition."""
    bad: NotRequired[
        "capo_cloudwatchomni.types.sli_period_condition.SliPeriodCondition"
    ]
    """A period is bad when its value meets this condition."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SliPeriods) -> dict:
    out: dict = {}
    if "period_minutes" in value:
        out["periodMinutes"] = value["period_minutes"]
    import capo_cloudwatchomni.types.alert_rule_query

    out["query"] = capo_cloudwatchomni.types.alert_rule_query._serialize_cbor(
        value["query"]
    )
    if "good" in value:
        import capo_cloudwatchomni.types.sli_period_condition

        out["good"] = capo_cloudwatchomni.types.sli_period_condition._serialize_cbor(
            value["good"]
        )
    if "bad" in value:
        import capo_cloudwatchomni.types.sli_period_condition

        out["bad"] = capo_cloudwatchomni.types.sli_period_condition._serialize_cbor(
            value["bad"]
        )
    return out


def _deserialize_cbor(data: dict) -> SliPeriods:
    out: SliPeriods = {}  # type: ignore[typeddict-item]
    if data.get("periodMinutes") is not None:
        out["period_minutes"] = data["periodMinutes"]
    if data.get("query") is not None:
        import capo_cloudwatchomni.types.alert_rule_query

        out["query"] = capo_cloudwatchomni.types.alert_rule_query._deserialize_cbor(
            data["query"]
        )
    else:
        raise DeserializationError("SliPeriods.query required")
    if data.get("good") is not None:
        import capo_cloudwatchomni.types.sli_period_condition

        out["good"] = capo_cloudwatchomni.types.sli_period_condition._deserialize_cbor(
            data["good"]
        )
    if data.get("bad") is not None:
        import capo_cloudwatchomni.types.sli_period_condition

        out["bad"] = capo_cloudwatchomni.types.sli_period_condition._deserialize_cbor(
            data["bad"]
        )
    return out
