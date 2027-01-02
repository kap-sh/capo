"""Generated from Smithy shape ``com.amazonaws.kms#SigningAlgorithmSpecList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kms.types.signing_algorithm_spec

SigningAlgorithmSpecList: TypeAlias = list[
    "capo_kms.types.signing_algorithm_spec.SigningAlgorithmSpec"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SigningAlgorithmSpecList:
    import capo_kms.types.signing_algorithm_spec

    out: SigningAlgorithmSpecList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kms.types.signing_algorithm_spec._deserialize_aws_json_1_1(item)
        )
    return out
