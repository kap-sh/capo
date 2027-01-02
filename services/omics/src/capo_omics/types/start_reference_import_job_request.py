"""Generated from Smithy shape ``com.amazonaws.omics#StartReferenceImportJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_omics.types.client_token
    import capo_omics.types.reference_store_id
    import capo_omics.types.role_arn
    import capo_omics.types.start_reference_import_job_source_list


class StartReferenceImportJobRequest(TypedDict, closed=True):
    reference_store_id: "capo_omics.types.reference_store_id.ReferenceStoreId"
    """<p>The job's reference store ID.</p>"""
    role_arn: "capo_omics.types.role_arn.RoleArn"
    """<p>A service role for the job.</p>"""
    client_token: NotRequired["capo_omics.types.client_token.ClientToken"]
    """<p>To ensure that jobs don't run multiple times, specify a unique token for each job.</p>"""
    sources: "capo_omics.types.start_reference_import_job_source_list.StartReferenceImportJobSourceList"
    """<p>The job's source files.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartReferenceImportJobRequest) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    import capo_omics.types.start_reference_import_job_source_list

    out["sources"] = (
        capo_omics.types.start_reference_import_job_source_list._serialize_json(
            value["sources"]
        )
    )
    return out
