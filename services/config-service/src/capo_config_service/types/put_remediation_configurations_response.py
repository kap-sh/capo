"""Generated from Smithy shape ``com.amazonaws.configservice#PutRemediationConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.failed_remediation_batches


class PutRemediationConfigurationsResponse(TypedDict, closed=True):
    failed_batches: NotRequired[
        "capo_config_service.types.failed_remediation_batches.FailedRemediationBatches"
    ]
    """<p>Returns a list of failed remediation batch objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRemediationConfigurationsResponse:
    out: PutRemediationConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedBatches") is not None:
        import capo_config_service.types.failed_remediation_batches

        out["failed_batches"] = (
            capo_config_service.types.failed_remediation_batches._deserialize_aws_json_1_1(
                data["FailedBatches"]
            )
        )
    return out
