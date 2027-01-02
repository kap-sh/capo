"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails(TypedDict, closed=True):
    hostname: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The hostname to use in the <b>/etc/hosts</b> entry.</p>"""
    ip_address: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p>The IP address to use in the <b>/etc/hosts</b> entry.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails,
) -> dict:
    out: dict = {}
    if "hostname" in value:
        out["Hostname"] = value["hostname"]
    if "ip_address" in value:
        out["IpAddress"] = value["ip_address"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails:
    out: AwsEcsTaskDefinitionContainerDefinitionsExtraHostsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Hostname") is not None:
        out["hostname"] = data["Hostname"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    return out
