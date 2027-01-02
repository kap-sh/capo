"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#VectorEnrichmentJobDataSourceConfigInput``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_sagemaker_geospatial.errors import DeserializationError, SerializationError
from capo_sagemaker_geospatial.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.vector_enrichment_job_s3_data


class VectorEnrichmentJobDataSourceConfigInputS3DataMember(TypedDict, closed=True):
    S3Data: "capo_sagemaker_geospatial.types.vector_enrichment_job_s3_data.VectorEnrichmentJobS3Data"


VectorEnrichmentJobDataSourceConfigInput: TypeAlias = (
    VectorEnrichmentJobDataSourceConfigInputS3DataMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: VectorEnrichmentJobDataSourceConfigInput) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"VectorEnrichmentJobDataSourceConfigInput: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "S3Data" in value:
        import capo_sagemaker_geospatial.types.vector_enrichment_job_s3_data

        return {
            "S3Data": capo_sagemaker_geospatial.types.vector_enrichment_job_s3_data._serialize_json(
                value["S3Data"]
            )
        }
    else:
        raise SerializationError(
            "VectorEnrichmentJobDataSourceConfigInput: no variant present"
        )


def _deserialize_json(data: dict) -> VectorEnrichmentJobDataSourceConfigInput:
    if data.get("S3Data") is not None:
        import capo_sagemaker_geospatial.types.vector_enrichment_job_s3_data

        return {
            "S3Data": capo_sagemaker_geospatial.types.vector_enrichment_job_s3_data._deserialize_json(
                data["S3Data"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "VectorEnrichmentJobDataSourceConfigInput: no recognized variant key"
        )
