"""Generated from Smithy shape ``com.amazonaws.comprehend#StopTrainingEntityRecognizerRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.entity_recognizer_arn


class StopTrainingEntityRecognizerRequest(TypedDict, closed=True):
    entity_recognizer_arn: (
        "capo_comprehend.types.entity_recognizer_arn.EntityRecognizerArn"
    )
    """<p>The Amazon Resource Name (ARN) that identifies the entity recognizer currently being trained.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: StopTrainingEntityRecognizerRequest) -> dict:
    out: dict = {}
    out["EntityRecognizerArn"] = value["entity_recognizer_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: StopTrainingEntityRecognizerRequest) -> dict:
    out: dict = {}
    out["EntityRecognizerArn"] = value["entity_recognizer_arn"]
    return out
