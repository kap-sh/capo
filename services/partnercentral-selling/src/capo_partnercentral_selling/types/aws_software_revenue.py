"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#AwsSoftwareRevenue``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.monetary_value


class AwsSoftwareRevenue(TypedDict, closed=True):
    value: NotRequired["capo_partnercentral_selling.types.monetary_value.MonetaryValue"]
    """<p>The committed value and currency for the procurement terms.</p>"""
    discount: NotRequired["str"]
    """<p>Discount percentage offered on the software revenue. Percent convention: 15.00 means 15%.</p>"""
    effective_date: NotRequired["str"]
    """<p>Contract effective (start) date in YYYY-MM-DD format.</p>"""
    expiration_date: NotRequired["str"]
    """<p>Contract expiration (end) date in YYYY-MM-DD format.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AwsSoftwareRevenue:
    out: AwsSoftwareRevenue = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        import capo_partnercentral_selling.types.monetary_value

        out["value"] = (
            capo_partnercentral_selling.types.monetary_value._deserialize_aws_json_1_0(
                data["Value"]
            )
        )
    if data.get("Discount") is not None:
        out["discount"] = data["Discount"]
    if data.get("EffectiveDate") is not None:
        out["effective_date"] = data["EffectiveDate"]
    if data.get("ExpirationDate") is not None:
        out["expiration_date"] = data["ExpirationDate"]
    return out


def _redact_sensitive(value: AwsSoftwareRevenue) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "value" in value:
        import capo_partnercentral_selling.types.monetary_value

        out["value"] = (
            capo_partnercentral_selling.types.monetary_value._redact_sensitive(
                value["value"]
            )
        )
    return out
