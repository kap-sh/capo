"""Generated from Smithy shape ``com.amazonaws.configservice#PutRemediationExceptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.failed_remediation_exception_batches


class PutRemediationExceptionsResponse(TypedDict, closed=True):
    failed_batches: NotRequired[
        "capo_config_service.types.failed_remediation_exception_batches.FailedRemediationExceptionBatches"
    ]
    """<p>Returns a list of failed remediation exceptions batch objects. Each object in the batch consists of a list of failed items and failure messages.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutRemediationExceptionsResponse:
    out: PutRemediationExceptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedBatches") is not None:
        import capo_config_service.types.failed_remediation_exception_batches

        out["failed_batches"] = (
            capo_config_service.types.failed_remediation_exception_batches._deserialize_aws_json_1_1(
                data["FailedBatches"]
            )
        )
    return out
