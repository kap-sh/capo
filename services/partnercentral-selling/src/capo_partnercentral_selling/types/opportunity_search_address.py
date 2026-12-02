"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#OpportunitySearchAddress``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.country_code


class OpportunitySearchAddress(TypedDict, closed=True):
    country_code: NotRequired[
        "capo_partnercentral_selling.types.country_code.CountryCode"
    ]
    """<p>The country of the end customer, in ISO 3166 alpha-2 format.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OpportunitySearchAddress) -> dict:
    out: dict = {}
    if "country_code" in value:
        import capo_partnercentral_selling.types.country_code

        out["CountryCode"] = (
            capo_partnercentral_selling.types.country_code.serialize_aws_json_1_0(
                value["country_code"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OpportunitySearchAddress:
    out: OpportunitySearchAddress = {}  # type: ignore[typeddict-item]
    if data.get("CountryCode") is not None:
        import capo_partnercentral_selling.types.country_code

        out["country_code"] = (
            capo_partnercentral_selling.types.country_code.deserialize_aws_json_1_0(
                data["CountryCode"]
            )
        )
    return out


def redact_sensitive(value: OpportunitySearchAddress) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "country_code" in value:
        out["country_code"] = "*** Sensitive Data Redacted ***"
    return out
