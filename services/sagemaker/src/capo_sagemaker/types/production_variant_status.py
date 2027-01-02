"""Generated from Smithy shape ``com.amazonaws.sagemaker#ProductionVariantStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.variant_status
    import capo_sagemaker.types.variant_status_message


class ProductionVariantStatus(TypedDict, closed=True):
    status: NotRequired["capo_sagemaker.types.variant_status.VariantStatus"]
    """<p>The endpoint variant status which describes the current deployment stage status or operational status.</p> <ul> <li> <p> <code>Creating</code>: Creating inference resources for the production variant.</p> </li> <li> <p> <code>Deleting</code>: Terminating inference resources for the production variant.</p> </li> <li> <p> <code>Updating</code>: Updating capacity for the production variant.</p> </li> <li> <p> <code>ActivatingTraffic</code>: Turning on traffic for the production variant.</p> </li> <li> <p> <code>Baking</code>: Waiting period to monitor the CloudWatch alarms in the automatic rollback configuration.</p> </li> </ul>"""
    status_message: NotRequired[
        "capo_sagemaker.types.variant_status_message.VariantStatusMessage"
    ]
    """<p>A message that describes the status of the production variant.</p>"""
    start_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The start time of the current status change.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProductionVariantStatus:
    out: ProductionVariantStatus = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sagemaker.types.variant_status

        out["status"] = capo_sagemaker.types.variant_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("StartTime") is not None:
        import capo_sagemaker.types.timestamp

        out["start_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartTime"]
        )
    return out
