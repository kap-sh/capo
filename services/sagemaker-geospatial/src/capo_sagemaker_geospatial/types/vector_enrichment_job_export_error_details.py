"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#VectorEnrichmentJobExportErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.vector_enrichment_job_export_error_type


class VectorEnrichmentJobExportErrorDetails(TypedDict, closed=True):
    type: NotRequired[
        "capo_sagemaker_geospatial.types.vector_enrichment_job_export_error_type.VectorEnrichmentJobExportErrorType"
    ]
    """<p>The output error details for an Export operation on a Vector Enrichment job.</p>"""
    message: NotRequired["str"]
    """<p>The message providing details about the errors generated during the Vector Enrichment job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VectorEnrichmentJobExportErrorDetails:
    out: VectorEnrichmentJobExportErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("Message") is not None:
        out["message"] = data["Message"]
    return out
