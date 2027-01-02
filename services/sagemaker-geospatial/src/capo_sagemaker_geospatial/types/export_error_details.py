"""Generated from Smithy shape ``com.amazonaws.sagemakergeospatial#ExportErrorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker_geospatial.types.export_error_details_output


class ExportErrorDetails(TypedDict, closed=True):
    export_results: NotRequired[
        "capo_sagemaker_geospatial.types.export_error_details_output.ExportErrorDetailsOutput"
    ]
    """<p>The structure for returning the export error details while exporting results of an Earth Observation job.</p>"""
    export_source_images: NotRequired[
        "capo_sagemaker_geospatial.types.export_error_details_output.ExportErrorDetailsOutput"
    ]
    """<p>The structure for returning the export error details while exporting the source images of an Earth Observation job.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ExportErrorDetails:
    out: ExportErrorDetails = {}  # type: ignore[typeddict-item]
    if data.get("ExportResults") is not None:
        import capo_sagemaker_geospatial.types.export_error_details_output

        out["export_results"] = (
            capo_sagemaker_geospatial.types.export_error_details_output._deserialize_json(
                data["ExportResults"]
            )
        )
    if data.get("ExportSourceImages") is not None:
        import capo_sagemaker_geospatial.types.export_error_details_output

        out["export_source_images"] = (
            capo_sagemaker_geospatial.types.export_error_details_output._deserialize_json(
                data["ExportSourceImages"]
            )
        )
    return out
