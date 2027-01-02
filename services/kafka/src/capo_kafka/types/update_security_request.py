"""Generated from Smithy shape ``com.amazonaws.kafka#UpdateSecurityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kafka.types.__string
    import capo_kafka.types.client_authentication
    import capo_kafka.types.encryption_info


class UpdateSecurityRequest(TypedDict, closed=True):
    client_authentication: NotRequired[
        "capo_kafka.types.client_authentication.ClientAuthentication"
    ]
    """<p>Includes all client authentication related information.</p>"""
    cluster_arn: "capo_kafka.types.__string.__string"
    """<p>The Amazon Resource Name (ARN) that uniquely identifies the cluster.</p>"""
    current_version: NotRequired["capo_kafka.types.__string.__string"]
    """<p>The version of the MSK cluster to update. Cluster versions aren't simple numbers. You can describe an MSK cluster to find its version. When this update operation is successful, it generates a new cluster version.</p>"""
    encryption_info: NotRequired["capo_kafka.types.encryption_info.EncryptionInfo"]
    """<p>Includes all encryption-related information.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateSecurityRequest) -> dict:
    out: dict = {}
    if "client_authentication" in value:
        import capo_kafka.types.client_authentication

        out["clientAuthentication"] = (
            capo_kafka.types.client_authentication._serialize_json(
                value["client_authentication"]
            )
        )
    if "current_version" in value:
        out["currentVersion"] = value["current_version"]
    if "encryption_info" in value:
        import capo_kafka.types.encryption_info

        out["encryptionInfo"] = capo_kafka.types.encryption_info._serialize_json(
            value["encryption_info"]
        )
    return out
