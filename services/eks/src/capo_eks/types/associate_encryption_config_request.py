"""Generated from Smithy shape ``com.amazonaws.eks#AssociateEncryptionConfigRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.encryption_config_list
    import capo_eks.types.string


class AssociateEncryptionConfigRequest(TypedDict, closed=True):
    cluster_name: "capo_eks.types.string.String"
    """<p>The name of your cluster.</p>"""
    encryption_config: "capo_eks.types.encryption_config_list.EncryptionConfigList"
    """<p>The configuration you are using for encryption.</p>"""
    client_request_token: NotRequired["capo_eks.types.string.String"]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssociateEncryptionConfigRequest) -> dict:
    out: dict = {}
    import capo_eks.types.encryption_config_list

    out["encryptionConfig"] = capo_eks.types.encryption_config_list._serialize_json(
        value["encryption_config"]
    )
    if "client_request_token" in value:
        out["clientRequestToken"] = value["client_request_token"]
    return out
