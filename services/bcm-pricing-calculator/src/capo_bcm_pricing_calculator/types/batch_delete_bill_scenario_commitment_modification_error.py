"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioCommitmentModificationError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error_code
    import capo_bcm_pricing_calculator.types.resource_id


class BatchDeleteBillScenarioCommitmentModificationError(TypedDict, closed=True):
    id: NotRequired["capo_bcm_pricing_calculator.types.resource_id.ResourceId"]
    """<p> The ID of the error. </p>"""
    error_code: NotRequired[
        "capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error_code.BatchDeleteBillScenarioCommitmentModificationErrorCode"
    ]
    """<p> The code associated with the error. </p>"""
    error_message: NotRequired["str"]
    """<p> The message that describes the error. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(
    data: dict,
) -> BatchDeleteBillScenarioCommitmentModificationError:
    out: BatchDeleteBillScenarioCommitmentModificationError = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    if data.get("errorCode") is not None:
        import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error_code

        out["error_code"] = (
            capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_error_code._deserialize_aws_json_1_0(
                data["errorCode"]
            )
        )
    if data.get("errorMessage") is not None:
        out["error_message"] = data["errorMessage"]
    return out
