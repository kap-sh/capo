"""Generated from Smithy shape ``com.amazonaws.payments#InNetBanking``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.bank_code
    import capo_payments.types.bank_name


class InNetBanking(TypedDict, closed=True):
    bank_code: "capo_payments.types.bank_code.BankCode"
    """<p>The code of the bank that the instrument is registered with.</p>"""
    bank_name: NotRequired["capo_payments.types.bank_name.BankName"]
    """<p>The name of the bank that the instrument is registered with.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: InNetBanking) -> dict:
    out: dict = {}
    out["bankCode"] = value["bank_code"]
    if "bank_name" in value:
        out["bankName"] = value["bank_name"]
    return out


def deserialize_aws_json_1_0(data: dict) -> InNetBanking:
    out: InNetBanking = {}  # type: ignore[typeddict-item]
    if data.get("bankCode") is not None:
        out["bank_code"] = data["bankCode"]
    else:
        out["bank_code"] = ""
    if data.get("bankName") is not None:
        out["bank_name"] = data["bankName"]
    return out
