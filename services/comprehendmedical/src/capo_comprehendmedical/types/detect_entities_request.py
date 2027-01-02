"""Generated from Smithy shape ``com.amazonaws.comprehendmedical#DetectEntitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehendmedical.types.bounded_length_string


class DetectEntitiesRequest(TypedDict, closed=True):
    text: "capo_comprehendmedical.types.bounded_length_string.BoundedLengthString"
    """<p> A UTF-8 text string containing the clinical content being examined for entities.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetectEntitiesRequest) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DetectEntitiesRequest) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    return out
