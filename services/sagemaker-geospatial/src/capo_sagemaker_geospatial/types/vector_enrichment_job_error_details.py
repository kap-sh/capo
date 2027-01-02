"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#VectorEnrichmentJobErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.vector_enrichment_job_error_type


class VectorEnrichmentJobErrorDetails(TypedDict, closed=True):
    error_type: NotRequired[
        "capo_sagemaker_geospatial.types.vector_enrichment_job_error_type.VectorEnrichmentJobErrorType"
    ]
    """<p>The type of error generated during the Vector Enrichment job.</p>"""
    error_message: NotRequired["str"]
    """<p>A message that you define and then is processed and rendered by the Vector Enrichment job when the error occurs.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> VectorEnrichmentJobErrorDetails:
    out: VectorEnrichmentJobErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("ErrorType") is not None:
        out["error_type"] = data["ErrorType"]
    if data.get("ErrorMessage") is not None:
        out["error_message"] = data["ErrorMessage"]
    return out
