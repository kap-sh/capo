"""Generated from Smithy shape ``com.amazonaws.comprehend#TextSegment``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.customer_input_string


class TextSegment(TypedDict, closed=True):
    text: "capo_comprehend.types.customer_input_string.CustomerInputString"
    """<p>The text content.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: TextSegment) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: TextSegment) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    return out


def _redact_sensitive(value: TextSegment) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
