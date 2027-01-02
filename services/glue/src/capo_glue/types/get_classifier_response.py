"""Generated from Smithy shape ``com.amazonaws.glue#GetClassifierResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.classifier


class GetClassifierResponse(TypedDict, closed=True):
    classifier: NotRequired["capo_glue.types.classifier.Classifier"]
    """<p>The requested classifier.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetClassifierResponse:
    out: GetClassifierResponse = {}  # type: ignore[typeddict-item]
    if data.get("Classifier") is not None:
        import capo_glue.types.classifier

        out["classifier"] = capo_glue.types.classifier._deserialize_aws_json_1_1(
            data["Classifier"]
        )
    return out
