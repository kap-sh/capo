"""Generated from Smithy shape ``com.amazonaws.eks#EncryptionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.provider
    import capo_eks.types.string_list


class EncryptionConfig(TypedDict, closed=True):
    resources: NotRequired["capo_eks.types.string_list.StringList"]
    """<important> <p>Amazon EKS encrypts all Kubernetes API data with envelope encryption by default for clusters running Kubernetes version 1.28 or higher, so this field no longer affects which resources are encrypted.</p> </important> <p>Specifies the resources to be encrypted. The only supported value is <code>secrets</code>.</p>"""
    provider: NotRequired["capo_eks.types.provider.Provider"]
    """<p>Key Management Service (KMS) key. Either the ARN or the alias can be used.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: EncryptionConfig) -> dict:
    out: dict = {}
    if "resources" in value:
        import capo_eks.types.string_list

        out["resources"] = capo_eks.types.string_list._serialize_json(
            value["resources"]
        )
    if "provider" in value:
        import capo_eks.types.provider

        out["provider"] = capo_eks.types.provider._serialize_json(value["provider"])
    return out


def _deserialize_json(data: dict) -> EncryptionConfig:
    out: EncryptionConfig = {}  # type: ignore[typeddict-item]
    if data.get("resources") is not None:
        import capo_eks.types.string_list

        out["resources"] = capo_eks.types.string_list._deserialize_json(
            data["resources"]
        )
    if data.get("provider") is not None:
        import capo_eks.types.provider

        out["provider"] = capo_eks.types.provider._deserialize_json(data["provider"])
    return out
