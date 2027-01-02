"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SloAlertCondition``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_cloudwatchomni.errors import DeserializationError, SerializationError
from capo_cloudwatchomni.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.slo_burn_rate_condition
    import capo_cloudwatchomni.types.slo_error_budget_condition


class SloAlertConditionBurnRateMember(TypedDict, closed=True):
    burnRate: "capo_cloudwatchomni.types.slo_burn_rate_condition.SloBurnRateCondition"


class SloAlertConditionErrorBudgetMember(TypedDict, closed=True):
    errorBudget: (
        "capo_cloudwatchomni.types.slo_error_budget_condition.SloErrorBudgetCondition"
    )


SloAlertCondition: TypeAlias = (
    SloAlertConditionBurnRateMember
    | SloAlertConditionErrorBudgetMember
    | UnknownUnionMember
)


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SloAlertCondition) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"SloAlertCondition: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "burnRate" in value:
        import capo_cloudwatchomni.types.slo_burn_rate_condition

        return {
            "burnRate": capo_cloudwatchomni.types.slo_burn_rate_condition._serialize_cbor(
                value["burnRate"]
            )
        }
    elif "errorBudget" in value:
        import capo_cloudwatchomni.types.slo_error_budget_condition

        return {
            "errorBudget": capo_cloudwatchomni.types.slo_error_budget_condition._serialize_cbor(
                value["errorBudget"]
            )
        }
    else:
        raise SerializationError("SloAlertCondition: no variant present")


def _deserialize_cbor(data: dict) -> SloAlertCondition:
    if data.get("burnRate") is not None:
        import capo_cloudwatchomni.types.slo_burn_rate_condition

        return {
            "burnRate": capo_cloudwatchomni.types.slo_burn_rate_condition._deserialize_cbor(
                data["burnRate"]
            )
        }
    elif data.get("errorBudget") is not None:
        import capo_cloudwatchomni.types.slo_error_budget_condition

        return {
            "errorBudget": capo_cloudwatchomni.types.slo_error_budget_condition._deserialize_cbor(
                data["errorBudget"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("SloAlertCondition: no recognized variant key")
