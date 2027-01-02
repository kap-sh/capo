"""Generated from Smithy shape ``com.amazonaws.comprehend#ContainsPiiEntitiesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_comprehend.types.language_code
    import capo_comprehend.types.string


class ContainsPiiEntitiesRequest(TypedDict, closed=True):
    text: "capo_comprehend.types.string.String"
    """<p>A UTF-8 text string. The maximum string size is 100 KB.</p>"""
    language_code: "capo_comprehend.types.language_code.LanguageCode"
    """<p>The language of the input documents.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ContainsPiiEntitiesRequest) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    import capo_comprehend.types.language_code

    out["LanguageCode"] = capo_comprehend.types.language_code._serialize_aws_json_1_1(
        value["language_code"]
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ContainsPiiEntitiesRequest) -> dict:
    out: dict = {}
    out["Text"] = value["text"]
    import capo_comprehend.types.language_code

    out["LanguageCode"] = capo_comprehend.types.language_code._serialize_cbor(
        value["language_code"]
    )
    return out
