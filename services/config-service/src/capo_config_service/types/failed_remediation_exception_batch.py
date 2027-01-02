"""Generated from Smithy shape ``com.amazonaws.configservice#FailedRemediationExceptionBatch``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.remediation_exceptions
    import capo_config_service.types.string


class FailedRemediationExceptionBatch(TypedDict, closed=True):
    failure_message: NotRequired["capo_config_service.types.string.String"]
    """<p>Returns a failure message. For example, the auto-remediation has failed.</p>"""
    failed_items: NotRequired[
        "capo_config_service.types.remediation_exceptions.RemediationExceptions"
    ]
    """<p>Returns remediation exception resource key object of the failed items.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FailedRemediationExceptionBatch:
    out: FailedRemediationExceptionBatch = {}  # type: ignore[typeddict-item]
    if data.get("FailureMessage") is not None:
        out["failure_message"] = data["FailureMessage"]
    if data.get("FailedItems") is not None:
        import capo_config_service.types.remediation_exceptions

        out["failed_items"] = (
            capo_config_service.types.remediation_exceptions._deserialize_aws_json_1_1(
                data["FailedItems"]
            )
        )
    return out
