"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CustomerAccountDetailsSummary``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.name


class CustomerAccountDetailsSummary(TypedDict, closed=True):
    company_name: "capo_partnercentral_selling.types.name.Name"
    """<p>The name of the customer company.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: CustomerAccountDetailsSummary) -> dict:
    out: dict = {}
    out["CompanyName"] = value["company_name"]
    return out


def deserialize_aws_json_1_0(data: dict) -> CustomerAccountDetailsSummary:
    out: CustomerAccountDetailsSummary = {}  # type: ignore[typeddict-item]
    if data.get("CompanyName") is not None:
        out["company_name"] = data["CompanyName"]
    else:
        out["company_name"] = ""
    return out


def redact_sensitive(value: CustomerAccountDetailsSummary) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "company_name" in value:
        out["company_name"] = "*** Sensitive Data Redacted ***"
    return out
