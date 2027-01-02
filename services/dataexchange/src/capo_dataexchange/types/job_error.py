"""Generated from Smithy shape ``com.amazonaws.dataexchange#JobError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.__double
    import capo_dataexchange.types.__string
    import capo_dataexchange.types.code
    import capo_dataexchange.types.details
    import capo_dataexchange.types.job_error_limit_name
    import capo_dataexchange.types.job_error_resource_types


class JobError(TypedDict, closed=True):
    code: "capo_dataexchange.types.code.Code"
    """<p>The code for the job error.</p>"""
    details: NotRequired["capo_dataexchange.types.details.Details"]
    """<p>The details about the job error.</p>"""
    limit_name: NotRequired[
        "capo_dataexchange.types.job_error_limit_name.JobErrorLimitName"
    ]
    """<p>The name of the limit that was reached.</p>"""
    limit_value: "capo_dataexchange.types.__double.__double"
    """<p>The value of the exceeded limit.</p>"""
    message: "capo_dataexchange.types.__string.__string"
    """<p>The message related to the job error.</p>"""
    resource_id: NotRequired["capo_dataexchange.types.__string.__string"]
    """<p>The unique identifier for the resource related to the error.</p>"""
    resource_type: NotRequired[
        "capo_dataexchange.types.job_error_resource_types.JobErrorResourceTypes"
    ]
    """<p>The type of resource related to the error.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> JobError:
    out: JobError = {}  # type: ignore[typeddict-item]
    if data.get("Code") is not None:
        out["code"] = data["Code"]
    else:
        out["code"] = ""
    if data.get("Details") is not None:
        import capo_dataexchange.types.details

        out["details"] = capo_dataexchange.types.details._deserialize_json(
            data["Details"]
        )
    if data.get("LimitName") is not None:
        out["limit_name"] = data["LimitName"]
    if data.get("LimitValue") is not None:
        out["limit_value"] = float(data["LimitValue"])
    else:
        out["limit_value"] = 0
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    else:
        out["message"] = ""
    if data.get("ResourceId") is not None:
        out["resource_id"] = data["ResourceId"]
    if data.get("ResourceType") is not None:
        out["resource_type"] = data["ResourceType"]
    return out
