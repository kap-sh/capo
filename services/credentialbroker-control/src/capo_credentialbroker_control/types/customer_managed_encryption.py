"""Generated from Smithy shape ``com.amazonaws.credentialbrokercontrol#CustomerManagedEncryption``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_credentialbroker_control.types.kms_key_identifier


class CustomerManagedEncryption(TypedDict, closed=True):
    kms_key_identifier: (
        "capo_credentialbroker_control.types.kms_key_identifier.KmsKeyIdentifier"
    )
    """<p>Identifier of the customer-managed KMS key used to encrypt cached tokens. Accepts a key ARN (<code>...:key/&lt;id&gt;</code>), an alias ARN (<code>...:alias/&lt;name&gt;</code>), or a bare alias name (<code>alias/&lt;name&gt;</code>). Any alias is dereferenced to its underlying key ARN via <code>kms:DescribeKey</code> at create/update time, and only the resolved key ARN is persisted and returned, a KMS alias is a mutable pointer, so pinning the key ARN keeps the configuration stable. A bare alias name resolves in the caller's own account and Region; to reference a key in a different account (cross-account), supply a full key ARN or alias ARN so the account is explicit.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CustomerManagedEncryption) -> dict:
    out: dict = {}
    out["kmsKeyIdentifier"] = value["kms_key_identifier"]
    return out


def _deserialize_json(data: dict) -> CustomerManagedEncryption:
    out: CustomerManagedEncryption = {}  # type: ignore[typeddict-item]
    if data.get("kmsKeyIdentifier") is not None:
        out["kms_key_identifier"] = data["kmsKeyIdentifier"]
    else:
        out["kms_key_identifier"] = ""
    return out
