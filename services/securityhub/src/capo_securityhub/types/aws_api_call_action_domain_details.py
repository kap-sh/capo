"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsApiCallActionDomainDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsApiCallActionDomainDetails(TypedDict, closed=True):
    domain: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The name of the DNS domain that issued the API call.</p> <p>Length Constraints: 128.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsApiCallActionDomainDetails) -> dict:
    out: dict = {}
    if "domain" in value:
        out["Domain"] = value["domain"]
    return out


def _deserialize_json(data: dict) -> AwsApiCallActionDomainDetails:
    out: AwsApiCallActionDomainDetails = {}  # type: ignore[typeddict-item]
    if data.get("Domain") is not None:
        out["domain"] = data["Domain"]
    return out
