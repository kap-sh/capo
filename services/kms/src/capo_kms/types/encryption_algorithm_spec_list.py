"""Generated from Smithy shape ``com.amazonaws.kms#EncryptionAlgorithmSpecList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.encryption_algorithm_spec

EncryptionAlgorithmSpecList: TypeAlias = list[
    "capo_kms.types.encryption_algorithm_spec.EncryptionAlgorithmSpec"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> EncryptionAlgorithmSpecList:
    import capo_kms.types.encryption_algorithm_spec

    out: EncryptionAlgorithmSpecList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kms.types.encryption_algorithm_spec._deserialize_aws_json_1_1(item)
        )
    return out
