"""Generated from Smithy shape ``com.amazonaws.payments#PaymentInstrumentDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_payments.errors import DeserializationError, SerializationError
from capo_payments.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_payments.types.card
    import capo_payments.types.cn_bank_redirect
    import capo_payments.types.in_net_banking
    import capo_payments.types.sepa_bank_account
    import capo_payments.types.uk_bacs_bank_account
    import capo_payments.types.upi
    import capo_payments.types.us_ach_bank_account


class PaymentInstrumentDetailsCardMember(TypedDict, closed=True):
    card: "capo_payments.types.card.Card"


class PaymentInstrumentDetailsUsAchBankAccountMember(TypedDict, closed=True):
    usAchBankAccount: "capo_payments.types.us_ach_bank_account.UsAchBankAccount"


class PaymentInstrumentDetailsSepaBankAccountMember(TypedDict, closed=True):
    sepaBankAccount: "capo_payments.types.sepa_bank_account.SepaBankAccount"


class PaymentInstrumentDetailsUkBacsBankAccountMember(TypedDict, closed=True):
    ukBacsBankAccount: "capo_payments.types.uk_bacs_bank_account.UkBacsBankAccount"


class PaymentInstrumentDetailsInNetBankingMember(TypedDict, closed=True):
    inNetBanking: "capo_payments.types.in_net_banking.InNetBanking"


class PaymentInstrumentDetailsCnBankRedirectMember(TypedDict, closed=True):
    cnBankRedirect: "capo_payments.types.cn_bank_redirect.CnBankRedirect"


class PaymentInstrumentDetailsUpiMember(TypedDict, closed=True):
    upi: "capo_payments.types.upi.Upi"


PaymentInstrumentDetails: TypeAlias = (
    PaymentInstrumentDetailsCardMember
    | PaymentInstrumentDetailsUsAchBankAccountMember
    | PaymentInstrumentDetailsSepaBankAccountMember
    | PaymentInstrumentDetailsUkBacsBankAccountMember
    | PaymentInstrumentDetailsInNetBankingMember
    | PaymentInstrumentDetailsCnBankRedirectMember
    | PaymentInstrumentDetailsUpiMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: PaymentInstrumentDetails) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PaymentInstrumentDetails: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "card" in value:
        import capo_payments.types.card

        return {"card": capo_payments.types.card.serialize_aws_json_1_0(value["card"])}
    elif "usAchBankAccount" in value:
        import capo_payments.types.us_ach_bank_account

        return {
            "usAchBankAccount": capo_payments.types.us_ach_bank_account.serialize_aws_json_1_0(
                value["usAchBankAccount"]
            )
        }
    elif "sepaBankAccount" in value:
        import capo_payments.types.sepa_bank_account

        return {
            "sepaBankAccount": capo_payments.types.sepa_bank_account.serialize_aws_json_1_0(
                value["sepaBankAccount"]
            )
        }
    elif "ukBacsBankAccount" in value:
        import capo_payments.types.uk_bacs_bank_account

        return {
            "ukBacsBankAccount": capo_payments.types.uk_bacs_bank_account.serialize_aws_json_1_0(
                value["ukBacsBankAccount"]
            )
        }
    elif "inNetBanking" in value:
        import capo_payments.types.in_net_banking

        return {
            "inNetBanking": capo_payments.types.in_net_banking.serialize_aws_json_1_0(
                value["inNetBanking"]
            )
        }
    elif "cnBankRedirect" in value:
        import capo_payments.types.cn_bank_redirect

        return {
            "cnBankRedirect": capo_payments.types.cn_bank_redirect.serialize_aws_json_1_0(
                value["cnBankRedirect"]
            )
        }
    elif "upi" in value:
        import capo_payments.types.upi

        return {"upi": capo_payments.types.upi.serialize_aws_json_1_0(value["upi"])}
    else:
        raise SerializationError("PaymentInstrumentDetails: no variant present")


def deserialize_aws_json_1_0(data: dict) -> PaymentInstrumentDetails:
    if data.get("card") is not None:
        import capo_payments.types.card

        return {"card": capo_payments.types.card.deserialize_aws_json_1_0(data["card"])}
    elif data.get("usAchBankAccount") is not None:
        import capo_payments.types.us_ach_bank_account

        return {
            "usAchBankAccount": capo_payments.types.us_ach_bank_account.deserialize_aws_json_1_0(
                data["usAchBankAccount"]
            )
        }
    elif data.get("sepaBankAccount") is not None:
        import capo_payments.types.sepa_bank_account

        return {
            "sepaBankAccount": capo_payments.types.sepa_bank_account.deserialize_aws_json_1_0(
                data["sepaBankAccount"]
            )
        }
    elif data.get("ukBacsBankAccount") is not None:
        import capo_payments.types.uk_bacs_bank_account

        return {
            "ukBacsBankAccount": capo_payments.types.uk_bacs_bank_account.deserialize_aws_json_1_0(
                data["ukBacsBankAccount"]
            )
        }
    elif data.get("inNetBanking") is not None:
        import capo_payments.types.in_net_banking

        return {
            "inNetBanking": capo_payments.types.in_net_banking.deserialize_aws_json_1_0(
                data["inNetBanking"]
            )
        }
    elif data.get("cnBankRedirect") is not None:
        import capo_payments.types.cn_bank_redirect

        return {
            "cnBankRedirect": capo_payments.types.cn_bank_redirect.deserialize_aws_json_1_0(
                data["cnBankRedirect"]
            )
        }
    elif data.get("upi") is not None:
        import capo_payments.types.upi

        return {"upi": capo_payments.types.upi.deserialize_aws_json_1_0(data["upi"])}
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "PaymentInstrumentDetails: no recognized variant key"
        )


def redact_sensitive(value: PaymentInstrumentDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "card" in value:
        import capo_payments.types.card

        out["card"] = capo_payments.types.card.redact_sensitive(value["card"])
    if "usAchBankAccount" in value:
        import capo_payments.types.us_ach_bank_account

        out["usAchBankAccount"] = (
            capo_payments.types.us_ach_bank_account.redact_sensitive(
                value["usAchBankAccount"]
            )
        )
    if "sepaBankAccount" in value:
        import capo_payments.types.sepa_bank_account

        out["sepaBankAccount"] = capo_payments.types.sepa_bank_account.redact_sensitive(
            value["sepaBankAccount"]
        )
    if "ukBacsBankAccount" in value:
        import capo_payments.types.uk_bacs_bank_account

        out["ukBacsBankAccount"] = (
            capo_payments.types.uk_bacs_bank_account.redact_sensitive(
                value["ukBacsBankAccount"]
            )
        )
    return out
