"""Generated from Smithy shape ``com.amazonaws.iotmanagedintegrations#RetryConfigCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot_managed_integrations.types.min_number_of_retries
    import capo_iot_managed_integrations.types.retry_criteria_failure_type


class RetryConfigCriteria(TypedDict, closed=True):
    failure_type: NotRequired[
        "capo_iot_managed_integrations.types.retry_criteria_failure_type.RetryCriteriaFailureType"
    ]
    """<p>Over-the-air (OTA) retry criteria failure type.</p>"""
    min_number_of_retries: NotRequired[
        "capo_iot_managed_integrations.types.min_number_of_retries.MinNumberOfRetries"
    ]
    """<p>The number of retries allowed for a failure type for the over-the-air (OTA) task.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RetryConfigCriteria) -> dict:
    out: dict = {}
    if "failure_type" in value:
        import capo_iot_managed_integrations.types.retry_criteria_failure_type

        out["FailureType"] = (
            capo_iot_managed_integrations.types.retry_criteria_failure_type._serialize_json(
                value["failure_type"]
            )
        )
    if "min_number_of_retries" in value:
        out["MinNumberOfRetries"] = value["min_number_of_retries"]
    return out


def _deserialize_json(data: dict) -> RetryConfigCriteria:
    out: RetryConfigCriteria = {}  # type: ignore[typeddict-item]
    if data.get("FailureType") is not None:
        import capo_iot_managed_integrations.types.retry_criteria_failure_type

        out["failure_type"] = (
            capo_iot_managed_integrations.types.retry_criteria_failure_type._deserialize_json(
                data["FailureType"]
            )
        )
    if data.get("MinNumberOfRetries") is not None:
        out["min_number_of_retries"] = data["MinNumberOfRetries"]
    return out
