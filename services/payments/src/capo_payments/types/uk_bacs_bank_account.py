"""Generated from Smithy shape ``com.amazonaws.payments#UkBacsBankAccount``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.account_holder_name
    import capo_payments.types.bank_account_number_tail
    import capo_payments.types.bank_account_type
    import capo_payments.types.bank_name


class UkBacsBankAccount(TypedDict, closed=True):
    account_number_tail: NotRequired[
        "capo_payments.types.bank_account_number_tail.BankAccountNumberTail"
    ]
    """<p>The last one to four characters of the account number. This member is absent until your bank provides the account details, for example before you complete authentication with your bank.</p>"""
    account_holder_name: NotRequired[
        "capo_payments.types.account_holder_name.AccountHolderName"
    ]
    """<p>The name on the account.</p>"""
    bank_name: NotRequired["capo_payments.types.bank_name.BankName"]
    """<p>The bank holding the account.</p>"""
    account_type: NotRequired["capo_payments.types.bank_account_type.BankAccountType"]
    """<p>Whether the account is a checking account or a savings account.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: UkBacsBankAccount) -> dict:
    out: dict = {}
    if "account_number_tail" in value:
        out["accountNumberTail"] = value["account_number_tail"]
    if "account_holder_name" in value:
        out["accountHolderName"] = value["account_holder_name"]
    if "bank_name" in value:
        out["bankName"] = value["bank_name"]
    if "account_type" in value:
        import capo_payments.types.bank_account_type

        out["accountType"] = (
            capo_payments.types.bank_account_type.serialize_aws_json_1_0(
                value["account_type"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> UkBacsBankAccount:
    out: UkBacsBankAccount = {}  # type: ignore[typeddict-item]
    if data.get("accountNumberTail") is not None:
        out["account_number_tail"] = data["accountNumberTail"]
    if data.get("accountHolderName") is not None:
        out["account_holder_name"] = data["accountHolderName"]
    if data.get("bankName") is not None:
        out["bank_name"] = data["bankName"]
    if data.get("accountType") is not None:
        import capo_payments.types.bank_account_type

        out["account_type"] = (
            capo_payments.types.bank_account_type.deserialize_aws_json_1_0(
                data["accountType"]
            )
        )
    return out


def redact_sensitive(value: UkBacsBankAccount) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "account_number_tail" in value:
        out["account_number_tail"] = "*** Sensitive Data Redacted ***"
    if "account_holder_name" in value:
        out["account_holder_name"] = "*** Sensitive Data Redacted ***"
    return out
