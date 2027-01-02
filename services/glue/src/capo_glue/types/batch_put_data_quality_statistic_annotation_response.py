"""Generated from Smithy shape ``com.amazonaws.glue#BatchPutDataQualityStatisticAnnotationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.annotation_error_list


class BatchPutDataQualityStatisticAnnotationResponse(TypedDict, closed=True):
    failed_inclusion_annotations: NotRequired[
        "capo_glue.types.annotation_error_list.AnnotationErrorList"
    ]
    """<p>A list of <code>AnnotationError</code>'s.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> BatchPutDataQualityStatisticAnnotationResponse:
    out: BatchPutDataQualityStatisticAnnotationResponse = {}  # type: ignore[typeddict-item]
    if data.get("FailedInclusionAnnotations") is not None:
        import capo_glue.types.annotation_error_list

        out["failed_inclusion_annotations"] = (
            capo_glue.types.annotation_error_list._deserialize_aws_json_1_1(
                data["FailedInclusionAnnotations"]
            )
        )
    return out
