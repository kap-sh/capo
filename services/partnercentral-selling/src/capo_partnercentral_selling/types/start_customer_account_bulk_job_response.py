"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#StartCustomerAccountBulkJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_job_arn
    import capo_partnercentral_selling.types.bulk_job_status
    import capo_partnercentral_selling.types.date_time
    import capo_partnercentral_selling.types.job_id


class StartCustomerAccountBulkJobResponse(TypedDict, closed=True):
    arn: "capo_partnercentral_selling.types.bulk_job_arn.BulkJobArn"
    """<p>The Amazon Resource Name (ARN) of the bulk job.</p>"""
    id: "capo_partnercentral_selling.types.job_id.JobId"
    """<p>The unique identifier of the bulk job.</p>"""
    status: "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus"
    """<p>The current status of the bulk job.</p>"""
    created_at: "capo_partnercentral_selling.types.date_time.DateTime"
    """<p>The date and time when the bulk job was created.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: StartCustomerAccountBulkJobResponse) -> dict:
    out: dict = {}
    out["Arn"] = value["arn"]
    out["Id"] = value["id"]
    import capo_partnercentral_selling.types.bulk_job_status

    out["Status"] = (
        capo_partnercentral_selling.types.bulk_job_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    import capo_partnercentral_selling.types.date_time

    out["CreatedAt"] = (
        capo_partnercentral_selling.types.date_time.serialize_aws_json_1_0(
            value["created_at"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> StartCustomerAccountBulkJobResponse:
    out: StartCustomerAccountBulkJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    else:
        out["arn"] = ""
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    else:
        out["id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.bulk_job_status

        out["status"] = (
            capo_partnercentral_selling.types.bulk_job_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_job_status.BulkJobStatus", ""
        )
    if data.get("CreatedAt") is not None:
        import capo_partnercentral_selling.types.date_time

        out["created_at"] = (
            capo_partnercentral_selling.types.date_time.deserialize_aws_json_1_0(
                data["CreatedAt"]
            )
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out
