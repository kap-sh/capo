"""Generated from Smithy shape ``com.amazonaws.lightsail#ImportKeyPairRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.base64
    import capo_lightsail.types.resource_name


class ImportKeyPairRequest(TypedDict, closed=True):
    key_pair_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the key pair for which you want to import the public key.</p>"""
    public_key_base64: "capo_lightsail.types.base64.Base64"
    """<p>A base64-encoded public key of the <code>ssh-rsa</code> type.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ImportKeyPairRequest) -> dict:
    out: dict = {}
    out["keyPairName"] = value["key_pair_name"]
    out["publicKeyBase64"] = value["public_key_base64"]
    return out
