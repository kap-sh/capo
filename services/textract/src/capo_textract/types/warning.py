"""Generated from Smithy shape ``com.amazonaws.textract#Warning``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.error_code
    import capo_textract.types.pages


class Warning(TypedDict, closed=True):
    error_code: NotRequired["capo_textract.types.error_code.ErrorCode"]
    """<p>The error code for the warning.</p>"""
    pages: NotRequired["capo_textract.types.pages.Pages"]
    """<p>A list of the pages that the warning applies to.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Warning:
    out: Warning = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("Pages") is not None:
        import capo_textract.types.pages

        out["pages"] = capo_textract.types.pages._deserialize_aws_json_1_1(
            data["Pages"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Warning:
    out: Warning = {}  # type: ignore[typeddict-item]
    if data.get("ErrorCode") is not None:
        out["error_code"] = data["ErrorCode"]
    if data.get("Pages") is not None:
        import capo_textract.types.pages

        out["pages"] = capo_textract.types.pages._deserialize_cbor(data["Pages"])
    return out
