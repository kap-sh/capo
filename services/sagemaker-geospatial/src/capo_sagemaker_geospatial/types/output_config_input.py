"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#OutputConfigInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_sagemaker_geospatial.errors import DeserializationError

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.export_s3_data_input


class OutputConfigInput(TypedDict, closed=True):
    s3_data: "capo_sagemaker_geospatial.types.export_s3_data_input.ExportS3DataInput"
    """<p>Path to Amazon S3 storage location for the output configuration file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputConfigInput) -> dict:
    out: dict = {}
    import capo_sagemaker_geospatial.types.export_s3_data_input

    out["S3Data"] = (
        capo_sagemaker_geospatial.types.export_s3_data_input._serialize_json(
            value["s3_data"]
        )
    )
    return out


def _deserialize_json(data: dict) -> OutputConfigInput:
    out: OutputConfigInput = {}  # type: ignore[typeddict-item]
    if data.get("S3Data") is not None:
        import capo_sagemaker_geospatial.types.export_s3_data_input

        out["s3_data"] = (
            capo_sagemaker_geospatial.types.export_s3_data_input._deserialize_json(
                data["S3Data"]
            )
        )
    else:
        raise DeserializationError("OutputConfigInput.s3_data required")
    return out
