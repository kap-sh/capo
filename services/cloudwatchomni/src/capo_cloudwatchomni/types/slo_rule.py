"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloRule``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.alert_evaluation
    import capo_cloudwatchomni.types.no_data
    import capo_cloudwatchomni.types.slo_alert_condition
    import capo_cloudwatchomni.types.slo_id


class SloRule(TypedDict, closed=True):
    slo_id: NotRequired["capo_cloudwatchomni.types.slo_id.SloId"]
    """The SLO the alert is built on. It must be in the same space as the alert, and the caller must be allowed to read it. Required on create; omit on update to keep the current SLO."""
    condition: NotRequired[
        "capo_cloudwatchomni.types.slo_alert_condition.SloAlertCondition"
    ]
    """What makes the alert fire. Exactly one member is set. Required on create; omit on update to keep the current condition. When supplied on update, the condition block is replaced whole."""
    evaluation: NotRequired[
        "capo_cloudwatchomni.types.alert_evaluation.AlertEvaluation"
    ]
    """The evaluation cadence and durations. Required on create; omit on update to keep the current evaluation settings. When supplied on update, the evaluation block is replaced whole."""
    no_data: NotRequired["capo_cloudwatchomni.types.no_data.NoData"]
    """How the alert behaves when no fresh SLO measurement is available. Omit on create to use NODATA. Omit on update to keep the current behavior. When supplied on update, the noData block is replaced whole."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloRule) -> dict:
    out: dict = {}
    if "slo_id" in value:
        out["sloId"] = value["slo_id"]
    if "condition" in value:
        import capo_cloudwatchomni.types.slo_alert_condition

        out["condition"] = (
            capo_cloudwatchomni.types.slo_alert_condition._serialize_cbor(
                value["condition"]
            )
        )
    if "evaluation" in value:
        import capo_cloudwatchomni.types.alert_evaluation

        out["evaluation"] = capo_cloudwatchomni.types.alert_evaluation._serialize_cbor(
            value["evaluation"]
        )
    if "no_data" in value:
        import capo_cloudwatchomni.types.no_data

        out["noData"] = capo_cloudwatchomni.types.no_data._serialize_cbor(
            value["no_data"]
        )
    return out


def _deserialize_cbor(data: dict) -> SloRule:
    out: SloRule = {}  # type: ignore[typeddict-item]
    if data.get("sloId") is not None:
        out["slo_id"] = data["sloId"]
    if data.get("condition") is not None:
        import capo_cloudwatchomni.types.slo_alert_condition

        out["condition"] = (
            capo_cloudwatchomni.types.slo_alert_condition._deserialize_cbor(
                data["condition"]
            )
        )
    if data.get("evaluation") is not None:
        import capo_cloudwatchomni.types.alert_evaluation

        out["evaluation"] = (
            capo_cloudwatchomni.types.alert_evaluation._deserialize_cbor(
                data["evaluation"]
            )
        )
    if data.get("noData") is not None:
        import capo_cloudwatchomni.types.no_data

        out["no_data"] = capo_cloudwatchomni.types.no_data._deserialize_cbor(
            data["noData"]
        )
    return out
