"""Generated from Smithy shape ``com.amazonaws.configservice#ConfigExportDeliveryInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.date
    import capo_config_service.types.delivery_status
    import capo_config_service.types.string


class ConfigExportDeliveryInfo(TypedDict, closed=True):
    last_status: NotRequired["capo_config_service.types.delivery_status.DeliveryStatus"]
    """<p>Status of the last attempted delivery.</p>"""
    last_error_code: NotRequired["capo_config_service.types.string.String"]
    """<p>The error code from the last attempted delivery.</p>"""
    last_error_message: NotRequired["capo_config_service.types.string.String"]
    """<p>The error message from the last attempted delivery.</p>"""
    last_attempt_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time of the last attempted delivery.</p>"""
    last_successful_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time of the last successful delivery.</p>"""
    next_delivery_time: NotRequired["capo_config_service.types.date.Date"]
    """<p>The time that the next delivery occurs.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ConfigExportDeliveryInfo:
    out: ConfigExportDeliveryInfo = {}  # type: ignore[typeddict-item]
    if data.get("lastStatus") is not None:
        import capo_config_service.types.delivery_status

        out["last_status"] = (
            capo_config_service.types.delivery_status._deserialize_aws_json_1_1(
                data["lastStatus"]
            )
        )
    if data.get("lastErrorCode") is not None:
        out["last_error_code"] = data["lastErrorCode"]
    if data.get("lastErrorMessage") is not None:
        out["last_error_message"] = data["lastErrorMessage"]
    if data.get("lastAttemptTime") is not None:
        import capo_config_service.types.date

        out["last_attempt_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["lastAttemptTime"]
            )
        )
    if data.get("lastSuccessfulTime") is not None:
        import capo_config_service.types.date

        out["last_successful_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["lastSuccessfulTime"]
            )
        )
    if data.get("nextDeliveryTime") is not None:
        import capo_config_service.types.date

        out["next_delivery_time"] = (
            capo_config_service.types.date._deserialize_aws_json_1_1(
                data["nextDeliveryTime"]
            )
        )
    return out
