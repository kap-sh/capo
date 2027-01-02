"""Generated from Smithy shape ``com.amazonaws.bcmpricingcalculator#BatchDeleteBillScenarioCommitmentModificationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_entries
    import capo_bcm_pricing_calculator.types.resource_id


class BatchDeleteBillScenarioCommitmentModificationRequest(TypedDict, closed=True):
    bill_scenario_id: "capo_bcm_pricing_calculator.types.resource_id.ResourceId"
    """<p> The ID of the Bill Scenario for which you want to delete the modeled commitment. </p>"""
    ids: "capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_entries.BatchDeleteBillScenarioCommitmentModificationEntries"
    """<p> List of commitments that you want to delete from the Bill Scenario. </p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(
    value: BatchDeleteBillScenarioCommitmentModificationRequest,
) -> dict:
    out: dict = {}
    out["billScenarioId"] = value["bill_scenario_id"]
    import capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_entries

    out["ids"] = (
        capo_bcm_pricing_calculator.types.batch_delete_bill_scenario_commitment_modification_entries._serialize_aws_json_1_0(
            value["ids"]
        )
    )
    return out
