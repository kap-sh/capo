"""Generated from Smithy shape ``com.amazonaws.payments#CnBankRedirect``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.bank_code


class CnBankRedirect(TypedDict, closed=True):
    bank_code: NotRequired["capo_payments.types.bank_code.BankCode"]
    """<p>The code of the bank that the instrument is registered with. This member is present only for retail instruments.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CnBankRedirect) -> dict:
    out: dict = {}
    if "bank_code" in value:
        out["bankCode"] = value["bank_code"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CnBankRedirect:
    out: CnBankRedirect = {}  # type: ignore[typeddict-item]
    if data.get("bankCode") is not None:
        out["bank_code"] = data["bankCode"]
    return out
