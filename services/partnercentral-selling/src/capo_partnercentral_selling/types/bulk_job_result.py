"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#BulkJobResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.bulk_record_status


class BulkJobResult(TypedDict, closed=True):
    request_id: "str"
    """<p>The identifier of the record in the bulk job file.</p>"""
    status: "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus"
    """<p>The outcome of processing the record.</p>"""
    resource_identifier: NotRequired["str"]
    """<p>This value is the identifier of the resource that Partner Central created or updated for the record. A failed record includes this value when Partner Central created the resource before the failure.</p>"""
    error_code: NotRequired["str"]
    """<p>A code that identifies why the record failed. Present only when the record failed.</p>"""
    error_message: NotRequired["str"]
    """<p>A description of why the record failed. Present only when the record failed.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BulkJobResult) -> dict:
    out: dict = {}
    out["RequestId"] = value["request_id"]
    import capo_partnercentral_selling.types.bulk_record_status

    out["Status"] = (
        capo_partnercentral_selling.types.bulk_record_status.serialize_aws_json_1_0(
            value["status"]
        )
    )
    if "resource_identifier" in value:
        out["ResourceIdentifier"] = value["resource_identifier"]
    if "error_code" in value:
        out["ErrorCode"] = value["error_code"]
    if "error_message" in value:
        out["ErrorMessage"] = value["error_message"]
    return out


def deserialize_aws_json_1_0(data: dict) -> BulkJobResult:
    out: BulkJobResult = {}  # type: ignore[typeddict-item]
    if data.get("RequestId") is not None:
        out["request_id"] = data["RequestId"]
    else:
        out["request_id"] = ""
    if data.get("Status") is not None:
        import capo_partnercentral_selling.types.bulk_record_status

        out["status"] = (
            capo_partnercentral_selling.types.bulk_record_status.deserialize_aws_json_1_0(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_partnercentral_selling.types.bulk_record_status.BulkRecordStatus", ""
        )
    if data.get("ResourceIdentifier") is not None:
        out["resource_identifier"] = data["ResourceIdentifier"]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
