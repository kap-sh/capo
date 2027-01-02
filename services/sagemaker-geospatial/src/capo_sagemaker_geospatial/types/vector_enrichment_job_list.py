"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#VectorEnrichmentJobList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.list_vector_enrichment_job_output_config

VectorEnrichmentJobList: TypeAlias = list[
    "capo_sagemaker_geospatial.types.list_vector_enrichment_job_output_config.ListVectorEnrichmentJobOutputConfig"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> VectorEnrichmentJobList:
    import capo_sagemaker_geospatial.types.list_vector_enrichment_job_output_config

    out: VectorEnrichmentJobList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_sagemaker_geospatial.types.list_vector_enrichment_job_output_config._deserialize_json(
                item
            )
        )
    return out
