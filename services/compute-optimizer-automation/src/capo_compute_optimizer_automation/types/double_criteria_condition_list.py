"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#DoubleCriteriaConditionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.double_criteria_condition

DoubleCriteriaConditionList: TypeAlias = list[
    "capo_compute_optimizer_automation.types.double_criteria_condition.DoubleCriteriaCondition"
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: DoubleCriteriaConditionList) -> list:
    import capo_compute_optimizer_automation.types.double_criteria_condition

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.double_criteria_condition._serialize_aws_json_1_0(
                item
            )
        )
    return out


def _deserialize_aws_json_1_0(data: list) -> DoubleCriteriaConditionList:
    import capo_compute_optimizer_automation.types.double_criteria_condition

    out: DoubleCriteriaConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.double_criteria_condition._deserialize_aws_json_1_0(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DoubleCriteriaConditionList) -> list:
    import capo_compute_optimizer_automation.types.double_criteria_condition

    out: list = []
    for item in value:
        out.append(
            capo_compute_optimizer_automation.types.double_criteria_condition._serialize_cbor(
                item
            )
        )
    return out


def _deserialize_cbor(data: list) -> DoubleCriteriaConditionList:
    import capo_compute_optimizer_automation.types.double_criteria_condition

    out: DoubleCriteriaConditionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_compute_optimizer_automation.types.double_criteria_condition._deserialize_cbor(
                item
            )
        )
    return out
