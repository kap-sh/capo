"""Generated from Smithy shape ``com.amazonaws.athena#CalculationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_athena.types.calculation_result_type
    import capo_athena.types.s3_uri


class CalculationResult(TypedDict, closed=True):
    std_out_s3_uri: NotRequired["capo_athena.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 location of the <code>stdout</code> file for the calculation.</p>"""
    std_error_s3_uri: NotRequired["capo_athena.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 location of the <code>stderr</code> error messages file for the calculation.</p>"""
    result_s3_uri: NotRequired["capo_athena.types.s3_uri.S3Uri"]
    """<p>The Amazon S3 location of the folder for the calculation results.</p>"""
    result_type: NotRequired[
        "capo_athena.types.calculation_result_type.CalculationResultType"
    ]
    """<p>The data format of the calculation result.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CalculationResult:
    out: CalculationResult = {}  # type: ignore[typeddict-item]
    if data.get("StdOutS3Uri") is not None:
        out["std_out_s3_uri"] = data["StdOutS3Uri"]
    if data.get("StdErrorS3Uri") is not None:
        out["std_error_s3_uri"] = data["StdErrorS3Uri"]
    if data.get("ResultS3Uri") is not None:
        out["result_s3_uri"] = data["ResultS3Uri"]
    if data.get("ResultType") is not None:
        out["result_type"] = data["ResultType"]
    return out
