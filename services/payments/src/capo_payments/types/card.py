"""Generated from Smithy shape ``com.amazonaws.payments#Card``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.bank_name
    import capo_payments.types.card_brand
    import capo_payments.types.card_type
    import capo_payments.types.country_code
    import capo_payments.types.expiration_month
    import capo_payments.types.expiration_year
    import capo_payments.types.last4


class Card(TypedDict, closed=True):
    brand: NotRequired["capo_payments.types.card_brand.CardBrand"]
    """<p>The network the card runs on.</p>"""
    last4: "capo_payments.types.last4.Last4"
    """<p>The last four digits of the card number.</p>"""
    expiration_month: NotRequired[
        "capo_payments.types.expiration_month.ExpirationMonth"
    ]
    """<p>The calendar month that the card expires in.</p>"""
    expiration_year: NotRequired["capo_payments.types.expiration_year.ExpirationYear"]
    """<p>The calendar year that the card expires in.</p>"""
    card_type: NotRequired["capo_payments.types.card_type.CardType"]
    """<p>Whether the card is a credit card or a debit card.</p>"""
    issuing_bank: NotRequired["capo_payments.types.bank_name.BankName"]
    """<p>The bank that issued the card.</p>"""
    issuer_country: NotRequired["capo_payments.types.country_code.CountryCode"]
    """<p>The country of the bank that issued the card.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: Card) -> dict:
    out: dict = {}
    if "brand" in value:
        import capo_payments.types.card_brand

        out["brand"] = capo_payments.types.card_brand.serialize_aws_json_1_0(
            value["brand"]
        )
    out["last4"] = value["last4"]
    if "expiration_month" in value:
        out["expirationMonth"] = value["expiration_month"]
    if "expiration_year" in value:
        out["expirationYear"] = value["expiration_year"]
    if "card_type" in value:
        import capo_payments.types.card_type

        out["cardType"] = capo_payments.types.card_type.serialize_aws_json_1_0(
            value["card_type"]
        )
    if "issuing_bank" in value:
        out["issuingBank"] = value["issuing_bank"]
    if "issuer_country" in value:
        out["issuerCountry"] = value["issuer_country"]
    return out


def deserialize_aws_json_1_0(data: dict) -> Card:
    out: Card = {}  # type: ignore[typeddict-item]
    if data.get("brand") is not None:
        import capo_payments.types.card_brand

        out["brand"] = capo_payments.types.card_brand.deserialize_aws_json_1_0(
            data["brand"]
        )
    if data.get("last4") is not None:
        out["last4"] = data["last4"]
    else:
        out["last4"] = ""
    if data.get("expirationMonth") is not None:
        out["expiration_month"] = data["expirationMonth"]
    if data.get("expirationYear") is not None:
        out["expiration_year"] = data["expirationYear"]
    if data.get("cardType") is not None:
        import capo_payments.types.card_type

        out["card_type"] = capo_payments.types.card_type.deserialize_aws_json_1_0(
            data["cardType"]
        )
    if data.get("issuingBank") is not None:
        out["issuing_bank"] = data["issuingBank"]
    if data.get("issuerCountry") is not None:
        out["issuer_country"] = data["issuerCountry"]
    return out


def redact_sensitive(value: Card) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "last4" in value:
        out["last4"] = "*** Sensitive Data Redacted ***"
    if "expiration_month" in value:
        out["expiration_month"] = "*** Sensitive Data Redacted ***"
    if "expiration_year" in value:
        out["expiration_year"] = "*** Sensitive Data Redacted ***"
    return out
