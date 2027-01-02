"""Generated from Smithy shape ``com.amazonaws.mgn#ImportFileEnrichment``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_mgn.types.checksum
    import capo_mgn.types.enrichment_target_s3_configuration
    import capo_mgn.types.import_file_enrichment_job_id
    import capo_mgn.types.import_file_enrichment_status
    import capo_mgn.types.large_bounded_string


class ImportFileEnrichment(TypedDict, closed=True):
    job_id: NotRequired[
        "capo_mgn.types.import_file_enrichment_job_id.ImportFileEnrichmentJobID"
    ]
    """<p>The unique identifier of the import file enrichment job.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the enrichment job was created.</p>"""
    ended_at: NotRequired["datetime.datetime"]
    """<p>The timestamp when the enrichment job completed or failed.</p>"""
    status: NotRequired[
        "capo_mgn.types.import_file_enrichment_status.ImportFileEnrichmentStatus"
    ]
    """<p>The current status of the import file enrichment job.</p>"""
    status_details: NotRequired[
        "capo_mgn.types.large_bounded_string.LargeBoundedString"
    ]
    """<p>Detailed status information about the enrichment job.</p>"""
    checksum: NotRequired["capo_mgn.types.checksum.Checksum"]
    """<p>The checksum of the enriched file for integrity verification.</p>"""
    s3_bucket_target: NotRequired[
        "capo_mgn.types.enrichment_target_s3_configuration.EnrichmentTargetS3Configuration"
    ]
    """<p>The target S3 configuration for the enriched import file.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ImportFileEnrichment:
    out: ImportFileEnrichment = {}  # type: ignore[typeddict-item]
    if data.get("jobID") is not None:
        out["job_id"] = data["jobID"]
    if data.get("createdAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["created_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["createdAt"]
        )
    if data.get("endedAt") is not None:
        import capo_mgn.types._prelude.timestamp

        out["ended_at"] = capo_mgn.types._prelude.timestamp._deserialize_json(
            data["endedAt"]
        )
    if data.get("status") is not None:
        out["status"] = data["status"]
    if data.get("statusDetails") is not None:
        out["status_details"] = data["statusDetails"]
    if data.get("checksum") is not None:
        import capo_mgn.types.checksum

        out["checksum"] = capo_mgn.types.checksum._deserialize_json(data["checksum"])
    if data.get("s3BucketTarget") is not None:
        import capo_mgn.types.enrichment_target_s3_configuration

        out["s3_bucket_target"] = (
            capo_mgn.types.enrichment_target_s3_configuration._deserialize_json(
                data["s3BucketTarget"]
            )
        )
    return out
