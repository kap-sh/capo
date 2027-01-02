"""Generated from Smithy shape ``com.amazonaws.textract#HumanLoopDataAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.content_classifiers


class HumanLoopDataAttributes(TypedDict, closed=True):
    content_classifiers: NotRequired[
        "capo_textract.types.content_classifiers.ContentClassifiers"
    ]
    """<p>Sets whether the input image is free of personally identifiable information or adult content.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HumanLoopDataAttributes) -> dict:
    out: dict = {}
    if "content_classifiers" in value:
        import capo_textract.types.content_classifiers

        out["ContentClassifiers"] = (
            capo_textract.types.content_classifiers._serialize_aws_json_1_1(
                value["content_classifiers"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HumanLoopDataAttributes) -> dict:
    out: dict = {}
    if "content_classifiers" in value:
        import capo_textract.types.content_classifiers

        out["ContentClassifiers"] = (
            capo_textract.types.content_classifiers._serialize_cbor(
                value["content_classifiers"]
            )
        )
    return out
