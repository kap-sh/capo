"""Generated from Smithy shape ``com.amazonaws.iotsitewise#WorkspaceEncryptionConfigurationInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.arn
    import capo_iotsitewise.types.encryption_type


class WorkspaceEncryptionConfigurationInfo(TypedDict, closed=True):
    encryption_type: "capo_iotsitewise.types.encryption_type.EncryptionType"
    """<p>The type of encryption used for the workspace.</p>"""
    kms_key_arn: NotRequired["capo_iotsitewise.types.arn.ARN"]
    """<p>The key ARN of the KMS key used for KMS encryption if <code>encryptionType</code> is <code>KMS_BASED_ENCRYPTION</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> WorkspaceEncryptionConfigurationInfo:
    out: WorkspaceEncryptionConfigurationInfo = {}  # type: ignore[typeddict-item]
    if data.get("encryptionType") is not None:
        import capo_iotsitewise.types.encryption_type

        out["encryption_type"] = (
            capo_iotsitewise.types.encryption_type._deserialize_json(
                data["encryptionType"]
            )
        )
    else:
        import typing

        out["encryption_type"] = typing.cast(
            "capo_iotsitewise.types.encryption_type.EncryptionType", ""
        )
    if data.get("kmsKeyArn") is not None:
        out["kms_key_arn"] = data["kmsKeyArn"]
    return out
