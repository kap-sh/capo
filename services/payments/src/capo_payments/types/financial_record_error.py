"""Generated from Smithy shape ``com.amazonaws.payments#FinancialRecordError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_payments.types.batch_error_code
    import capo_payments.types.financial_record_key


class FinancialRecordError(TypedDict, closed=True):
    key: "capo_payments.types.financial_record_key.FinancialRecordKey"
    """<p>The key of the record that couldn't be retrieved, as you requested it.</p>"""
    code: "capo_payments.types.batch_error_code.BatchErrorCode"
    """<p>The error code that indicates why the retrieval failed. The following values are valid:</p> <ul> <li> <p> <code>NOT_FOUND</code> – No financial record on your account matches the key.</p> </li> <li> <p> <code>INTERNAL_ERROR</code> – An internal error occurred while processing this record. The other records in the request are unaffected. You can retry this record.</p> </li> </ul>"""
    message: "str"
    """<p>A description of why the operation couldn't retrieve this record. The wording can change at any time and isn't localized, so don't parse this value. To handle the error in your code, use <code>code</code> instead.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: FinancialRecordError) -> dict:
    out: dict = {}
    import capo_payments.types.financial_record_key

    out["key"] = capo_payments.types.financial_record_key.serialize_aws_json_1_0(
        value["key"]
    )
    import capo_payments.types.batch_error_code

    out["code"] = capo_payments.types.batch_error_code.serialize_aws_json_1_0(
        value["code"]
    )
    out["message"] = value["message"]
    return out


def deserialize_aws_json_1_0(data: dict) -> FinancialRecordError:
    out: FinancialRecordError = {}  # type: ignore[typeddict-item]
    if data.get("key") is not None:
        import capo_payments.types.financial_record_key

        out["key"] = capo_payments.types.financial_record_key.deserialize_aws_json_1_0(
            data["key"]
        )
    else:
        out["key"] = {"$unknown": {"name": ""}}
    if data.get("code") is not None:
        import capo_payments.types.batch_error_code

        out["code"] = capo_payments.types.batch_error_code.deserialize_aws_json_1_0(
            data["code"]
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_payments.types.batch_error_code.BatchErrorCode", ""
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
