"""Generated from Smithy shape ``com.amazonaws.sagemaker#AuthorizedUrlConfigs``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_sagemaker.types.authorized_url

AuthorizedUrlConfigs: TypeAlias = list[
    "capo_sagemaker.types.authorized_url.AuthorizedUrl"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AuthorizedUrlConfigs:
    import capo_sagemaker.types.authorized_url

    out: AuthorizedUrlConfigs = []
    for item in data:
        if item is None:
            continue
        out.append(capo_sagemaker.types.authorized_url._deserialize_aws_json_1_1(item))
    return out
