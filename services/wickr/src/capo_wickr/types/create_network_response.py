"""Generated from Smithy shape ``com.amazonaws.wickr#CreateNetworkResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_wickr.types.generic_string
    import capo_wickr.types.network_id


class CreateNetworkResponse(TypedDict, closed=True):
    network_id: NotRequired["capo_wickr.types.network_id.NetworkId"]
    """<p>The unique identifier assigned to the newly created network.</p>"""
    network_name: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The name of the newly created network.</p>"""
    encryption_key_arn: NotRequired["capo_wickr.types.generic_string.GenericString"]
    """<p>The ARN of the KMS key being used to encrypt sensitive data in the network.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateNetworkResponse:
    out: CreateNetworkResponse = {}  # type: ignore[typeddict-item]
    if data.get("networkId") is not None:
        out["network_id"] = data["networkId"]
    if data.get("networkName") is not None:
        out["network_name"] = data["networkName"]
    if data.get("encryptionKeyArn") is not None:
        out["encryption_key_arn"] = data["encryptionKeyArn"]
    return out
