"""Generated from Smithy shape ``com.amazonaws.ecs#DeploymentEphemeralStorage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.string


class DeploymentEphemeralStorage(TypedDict, closed=True):
    kms_key_id: NotRequired["capo_ecs.types.string.String"]
    """<p>Specify an Key Management Service key ID to encrypt the ephemeral storage for deployment.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DeploymentEphemeralStorage:
    out: DeploymentEphemeralStorage = {}  # type: ignore[typeddict-item]
    if data.get("kmsKeyId") is not None:
        out["kms_key_id"] = data["kmsKeyId"]
    return out
