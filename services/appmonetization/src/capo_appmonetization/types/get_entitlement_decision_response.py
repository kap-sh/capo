"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetEntitlementDecisionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.entitlement_decision
    import capo_appmonetization.types.entitlement_metrics_list
    import capo_appmonetization.types.entitlement_reason
    import capo_appmonetization.types.plan_id


class GetEntitlementDecisionResponse(TypedDict, closed=True):
    decision: "capo_appmonetization.types.entitlement_decision.EntitlementDecision"
    """The decision indicating whether the user may perform the action."""
    reason: "capo_appmonetization.types.entitlement_reason.EntitlementReason"
    """The reason behind the decision."""
    plan_id: NotRequired["capo_appmonetization.types.plan_id.PlanId"]
    """The ID of the plan the decision was evaluated against, when the user has a subscription."""
    metrics: NotRequired[
        "capo_appmonetization.types.entitlement_metrics_list.EntitlementMetricsList"
    ]
    """The per-metric quota status relevant to the decision."""


# --- restJson1 ser/de ---
def serialize_json(value: GetEntitlementDecisionResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.entitlement_decision

    out["decision"] = capo_appmonetization.types.entitlement_decision.serialize_json(
        value["decision"]
    )
    import capo_appmonetization.types.entitlement_reason

    out["reason"] = capo_appmonetization.types.entitlement_reason.serialize_json(
        value["reason"]
    )
    if "plan_id" in value:
        out["planId"] = value["plan_id"]
    if "metrics" in value:
        import capo_appmonetization.types.entitlement_metrics_list

        out["metrics"] = (
            capo_appmonetization.types.entitlement_metrics_list.serialize_json(
                value["metrics"]
            )
        )
    return out


def deserialize_json(data: dict) -> GetEntitlementDecisionResponse:
    out: GetEntitlementDecisionResponse = {}  # type: ignore[typeddict-item]
    if data.get("decision") is not None:
        import capo_appmonetization.types.entitlement_decision

        out["decision"] = (
            capo_appmonetization.types.entitlement_decision.deserialize_json(
                data["decision"]
            )
        )
    else:
        import typing

        out["decision"] = typing.cast(
            "capo_appmonetization.types.entitlement_decision.EntitlementDecision", ""
        )
    if data.get("reason") is not None:
        import capo_appmonetization.types.entitlement_reason

        out["reason"] = capo_appmonetization.types.entitlement_reason.deserialize_json(
            data["reason"]
        )
    else:
        raise DeserializationError("GetEntitlementDecisionResponse.reason required")
    if data.get("planId") is not None:
        out["plan_id"] = data["planId"]
    if data.get("metrics") is not None:
        import capo_appmonetization.types.entitlement_metrics_list

        out["metrics"] = (
            capo_appmonetization.types.entitlement_metrics_list.deserialize_json(
                data["metrics"]
            )
        )
    return out
