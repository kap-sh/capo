"""Generated from Smithy shape ``com.amazonaws.connect#SignInDistributionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.sign_in_distribution

SignInDistributionList: TypeAlias = list[
    "capo_connect.types.sign_in_distribution.SignInDistribution"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SignInDistributionList) -> list:
    import capo_connect.types.sign_in_distribution

    out: list = []
    for item in value:
        out.append(capo_connect.types.sign_in_distribution._serialize_json(item))
    return out


def _deserialize_json(data: list) -> SignInDistributionList:
    import capo_connect.types.sign_in_distribution

    out: SignInDistributionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.sign_in_distribution._deserialize_json(item))
    return out
