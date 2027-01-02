"""Generated from Smithy shape ``com.amazonaws.sagemaker#TrainingPlanExtension``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.availability_zone_id
    import capo_sagemaker.types.currency_code
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.training_plan_extension_duration_hours
    import capo_sagemaker.types.training_plan_extension_offering_id


class TrainingPlanExtension(TypedDict, closed=True):
    training_plan_extension_offering_id: NotRequired[
        "capo_sagemaker.types.training_plan_extension_offering_id.TrainingPlanExtensionOfferingId"
    ]
    """<p>The unique identifier of the extension offering that was used to create this extension.</p>"""
    extended_at: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The timestamp when the extension was created.</p>"""
    start_date: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The start date of the extension period.</p>"""
    end_date: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>The end date of the extension period.</p>"""
    status: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The current status of the extension (e.g., Pending, Active, Scheduled, Failed, Expired).</p>"""
    payment_status: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The payment processing status of the extension.</p>"""
    availability_zone: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The Availability Zone of the extension.</p>"""
    availability_zone_id: NotRequired[
        "capo_sagemaker.types.availability_zone_id.AvailabilityZoneId"
    ]
    """<p>The Availability Zone ID of the extension.</p>"""
    duration_hours: NotRequired[
        "capo_sagemaker.types.training_plan_extension_duration_hours.TrainingPlanExtensionDurationHours"
    ]
    """<p>The duration of the extension in hours.</p>"""
    upfront_fee: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The upfront fee for the extension.</p>"""
    currency_code: NotRequired["capo_sagemaker.types.currency_code.CurrencyCode"]
    """<p>The currency code for the upfront fee (e.g., USD).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrainingPlanExtension:
    out: TrainingPlanExtension = {}  # type: ignore[typeddict-item]
    if data.get("TrainingPlanExtensionOfferingId") is not None:
        out["training_plan_extension_offering_id"] = data[
            "TrainingPlanExtensionOfferingId"
        ]
    if data.get("ExtendedAt") is not None:
        import capo_sagemaker.types.timestamp

        out["extended_at"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["ExtendedAt"]
        )
    if data.get("StartDate") is not None:
        import capo_sagemaker.types.timestamp

        out["start_date"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["StartDate"]
        )
    if data.get("EndDate") is not None:
        import capo_sagemaker.types.timestamp

        out["end_date"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["EndDate"]
        )
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    if data.get("PaymentStatus") is not None:
        out["payment_status"] = data["PaymentStatus"]
    if data.get("AvailabilityZone") is not None:
        out["availability_zone"] = data["AvailabilityZone"]
    if data.get("AvailabilityZoneId") is not None:
        out["availability_zone_id"] = data["AvailabilityZoneId"]
    if data.get("DurationHours") is not None:
        out["duration_hours"] = data["DurationHours"]
    if data.get("UpfrontFee") is not None:
        out["upfront_fee"] = data["UpfrontFee"]
    if data.get("CurrencyCode") is not None:
        out["currency_code"] = data["CurrencyCode"]
    return out
