"""Generated from Smithy shape ``com.amazonaws.comprehend#DetectSyntaxRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.customer_input_string
    import capo_comprehend.types.syntax_language_code


class DetectSyntaxRequest(TypedDict, closed=True):
    text: "capo_comprehend.types.customer_input_string.CustomerInputString"
    """<p>A UTF-8 string. The maximum string size is 5 KB.</p>"""
    language_code: "capo_comprehend.types.syntax_language_code.SyntaxLanguageCode"
    """<p>The language code of the input documents. You can specify any of the following languages supported by Amazon Comprehend: German ("de"), English ("en"), Spanish ("es"), French ("fr"), Italian ("it"), or Portuguese ("pt").</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DetectSyntaxRequest) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    import capo_comprehend.types.syntax_language_code

    out["LanguageCode"] = (
        capo_comprehend.types.syntax_language_code._serialize_aws_json_1_1(
            value["language_code"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DetectSyntaxRequest) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    import capo_comprehend.types.syntax_language_code

    out["LanguageCode"] = capo_comprehend.types.syntax_language_code._serialize_cbor(
        value["language_code"]
    )
    return out


def _redact_sensitive(value: DetectSyntaxRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "text" in value:
        out["text"] = "*** Sensitive Data Redacted ***"
    return out
