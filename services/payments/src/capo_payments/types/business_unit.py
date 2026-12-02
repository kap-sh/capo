"""Generated from Smithy shape ``com.amazonaws.payments#BusinessUnit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_payments.types.line_of_business
    import capo_payments.types.merchant_of_record


class BusinessUnit(TypedDict, closed=True):
    merchant_of_record: "capo_payments.types.merchant_of_record.MerchantOfRecord"
    """<p>The Amazon Web Services entity that issued the invoice and collects payment for it, such as <code>Amazon Web Services, Inc.</code> or <code>Amazon Web Services EMEA SARL</code>. This is the invoicing entity shown in the Amazon Web Services Billing and Cost Management console. For Amazon Web Services Marketplace purchases, it can differ from the seller of record.</p>"""
    line_of_business: NotRequired["capo_payments.types.line_of_business.LineOfBusiness"]
    """<p>The line of business within the merchant of record that issued the record. This member is absent when the line of business isn't known for the record. The following values are valid:</p> <ul> <li> <p> <code>AWS_CLOUD_SERVICES</code> – Your usage of Amazon Web Services services.</p> </li> <li> <p> <code>PROSERVE_MARKETING_AND_TRAINING</code> – Amazon Web Services Professional Services, marketing, and training: consulting, events, and training that Amazon Web Services sells.</p> </li> <li> <p> <code>AWS_MARKETPLACE</code> – Products that you bought from sellers in Amazon Web Services Marketplace.</p> </li> </ul>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: BusinessUnit) -> dict:
    out: dict = {}
    out["merchantOfRecord"] = value["merchant_of_record"]
    if "line_of_business" in value:
        import capo_payments.types.line_of_business

        out["lineOfBusiness"] = (
            capo_payments.types.line_of_business.serialize_aws_json_1_0(
                value["line_of_business"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> BusinessUnit:
    out: BusinessUnit = {}  # type: ignore[typeddict-item]
    if data.get("merchantOfRecord") is not None:
        out["merchant_of_record"] = data["merchantOfRecord"]
    else:
        out["merchant_of_record"] = ""
    if data.get("lineOfBusiness") is not None:
        import capo_payments.types.line_of_business

        out["line_of_business"] = (
            capo_payments.types.line_of_business.deserialize_aws_json_1_0(
                data["lineOfBusiness"]
            )
        )
    return out
