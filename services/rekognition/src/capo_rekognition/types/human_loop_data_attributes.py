"""Generated from Smithy shape ``com.amazonaws.rekognition#HumanLoopDataAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_rekognition.types.content_classifiers


class HumanLoopDataAttributes(TypedDict, closed=True):
    content_classifiers: NotRequired[
        "capo_rekognition.types.content_classifiers.ContentClassifiers"
    ]
    """<p>Sets whether the input image is free of personally identifiable information.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HumanLoopDataAttributes) -> dict:
    out: dict = {}
    if "content_classifiers" in value:
        import capo_rekognition.types.content_classifiers

        out["ContentClassifiers"] = (
            capo_rekognition.types.content_classifiers._serialize_aws_json_1_1(
                value["content_classifiers"]
            )
        )
    return out
