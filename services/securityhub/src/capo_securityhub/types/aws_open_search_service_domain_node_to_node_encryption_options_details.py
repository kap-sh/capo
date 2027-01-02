"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.boolean


class AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails(
    TypedDict, closed=True
):
    enabled: NotRequired["capo_securityhub.types.boolean.Boolean"]
    """<p>Whether node-to-node encryption is enabled.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails,
) -> dict:
    out: dict = {}
    if "enabled" in value:
        out["Enabled"] = value["enabled"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails:
    out: AwsOpenSearchServiceDomainNodeToNodeEncryptionOptionsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Enabled") is not None:
        out["enabled"] = data["Enabled"]
    return out
