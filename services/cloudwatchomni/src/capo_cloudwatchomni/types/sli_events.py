"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SliEvents``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_cloudwatchomni.errors import DeserializationError

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_rule_query


class SliEvents(TypedDict, closed=True):
    bad: NotRequired["capo_cloudwatchomni.types.alert_rule_query.AlertRuleQuery"]
    """Query counting bad events over the given range."""
    good: NotRequired["capo_cloudwatchomni.types.alert_rule_query.AlertRuleQuery"]
    """Query counting good events over the given range."""
    total: "capo_cloudwatchomni.types.alert_rule_query.AlertRuleQuery"
    """Query counting all events over the given range."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SliEvents) -> dict:
    out: dict = {}
    if "bad" in value:
        import capo_cloudwatchomni.types.alert_rule_query

        out["bad"] = capo_cloudwatchomni.types.alert_rule_query._serialize_cbor(
            value["bad"]
        )
    if "good" in value:
        import capo_cloudwatchomni.types.alert_rule_query

        out["good"] = capo_cloudwatchomni.types.alert_rule_query._serialize_cbor(
            value["good"]
        )
    import capo_cloudwatchomni.types.alert_rule_query

    out["total"] = capo_cloudwatchomni.types.alert_rule_query._serialize_cbor(
        value["total"]
    )
    return out


def _deserialize_cbor(data: dict) -> SliEvents:
    out: SliEvents = {}  # type: ignore[typeddict-item]
    if data.get("bad") is not None:
        import capo_cloudwatchomni.types.alert_rule_query

        out["bad"] = capo_cloudwatchomni.types.alert_rule_query._deserialize_cbor(
            data["bad"]
        )
    if data.get("good") is not None:
        import capo_cloudwatchomni.types.alert_rule_query

        out["good"] = capo_cloudwatchomni.types.alert_rule_query._deserialize_cbor(
            data["good"]
        )
    if data.get("total") is not None:
        import capo_cloudwatchomni.types.alert_rule_query

        out["total"] = capo_cloudwatchomni.types.alert_rule_query._deserialize_cbor(
            data["total"]
        )
    else:
        raise DeserializationError("SliEvents.total required")
    return out
