"""Generated from Smithy shape ``com.amazonaws.ecr#AuthorizationDataList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ecr.types.authorization_data

AuthorizationDataList: TypeAlias = list[
    "capo_ecr.types.authorization_data.AuthorizationData"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AuthorizationDataList:
    import capo_ecr.types.authorization_data

    out: AuthorizationDataList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ecr.types.authorization_data._deserialize_aws_json_1_1(item))
    return out
