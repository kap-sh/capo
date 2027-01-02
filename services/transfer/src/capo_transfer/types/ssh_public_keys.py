"""Generated from Smithy shape ``com.amazonaws.transfer#SshPublicKeys``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_transfer.types.ssh_public_key

SshPublicKeys: TypeAlias = list["capo_transfer.types.ssh_public_key.SshPublicKey"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SshPublicKeys:
    import capo_transfer.types.ssh_public_key

    out: SshPublicKeys = []
    for item in data:
        if item is None:
            continue
        out.append(capo_transfer.types.ssh_public_key._deserialize_aws_json_1_1(item))
    return out
