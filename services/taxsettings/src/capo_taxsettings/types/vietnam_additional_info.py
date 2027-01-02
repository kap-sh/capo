"""Generated from Smithy shape ``com.amazonaws.taxsettings#VietnamAdditionalInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_taxsettings.types.date_string
    import capo_taxsettings.types.electronic_transaction_code_number
    import capo_taxsettings.types.enterprise_identification_number
    import capo_taxsettings.types.payment_voucher_number


class VietnamAdditionalInfo(TypedDict, closed=True):
    enterprise_identification_number: NotRequired[
        "capo_taxsettings.types.enterprise_identification_number.EnterpriseIdentificationNumber"
    ]
    """<p>The enterprise identification number for tax registration. Required when <code>vatCreditMethod</code> is <code>true</code>; must not be specified when it is <code>false</code>.</p>"""
    electronic_transaction_code_number: NotRequired[
        "capo_taxsettings.types.electronic_transaction_code_number.ElectronicTransactionCodeNumber"
    ]
    """<p>The electronic transaction code number on the tax return document. Required when <code>vatCreditMethod</code> is <code>true</code>; must not be specified when it is <code>false</code>.</p>"""
    payment_voucher_number: NotRequired[
        "capo_taxsettings.types.payment_voucher_number.PaymentVoucherNumber"
    ]
    """<p>The payment voucher number on the tax return payment document. Required when <code>vatCreditMethod</code> is <code>true</code>; must not be specified when it is <code>false</code>.</p>"""
    payment_voucher_number_date: NotRequired[
        "capo_taxsettings.types.date_string.DateString"
    ]
    """<p>The date on the tax return payment document. Required when <code>vatCreditMethod</code> is <code>true</code>; must not be specified when it is <code>false</code>.</p>"""
    vat_credit_method: NotRequired["bool"]
    """<p>Whether your business applies the VAT credit method in Vietnam. Specify <code>true</code> for a business (sector <code>Business</code>) or <code>false</code> for an individual (sector <code>Individual</code>).</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: VietnamAdditionalInfo) -> dict:
    out: dict = {}
    if "enterprise_identification_number" in value:
        out["enterpriseIdentificationNumber"] = value[
            "enterprise_identification_number"
        ]
    if "electronic_transaction_code_number" in value:
        out["electronicTransactionCodeNumber"] = value[
            "electronic_transaction_code_number"
        ]
    if "payment_voucher_number" in value:
        out["paymentVoucherNumber"] = value["payment_voucher_number"]
    if "payment_voucher_number_date" in value:
        out["paymentVoucherNumberDate"] = value["payment_voucher_number_date"]
    if "vat_credit_method" in value:
        out["vatCreditMethod"] = value["vat_credit_method"]
    return out


def _deserialize_json(data: dict) -> VietnamAdditionalInfo:
    out: VietnamAdditionalInfo = {}  # type: ignore[typeddict-item]
    if data.get("enterpriseIdentificationNumber") is not None:
        out["enterprise_identification_number"] = data["enterpriseIdentificationNumber"]
    if data.get("electronicTransactionCodeNumber") is not None:
        out["electronic_transaction_code_number"] = data[
            "electronicTransactionCodeNumber"
        ]
    if data.get("paymentVoucherNumber") is not None:
        out["payment_voucher_number"] = data["paymentVoucherNumber"]
    if data.get("paymentVoucherNumberDate") is not None:
        out["payment_voucher_number_date"] = data["paymentVoucherNumberDate"]
    if data.get("vatCreditMethod") is not None:
        out["vat_credit_method"] = data["vatCreditMethod"]
    return out
