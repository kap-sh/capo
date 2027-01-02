"""Generated from Smithy shape ``com.amazonaws.batch#ImagePullSecrets``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.image_pull_secret

ImagePullSecrets: TypeAlias = list["capo_batch.types.image_pull_secret.ImagePullSecret"]


# --- restJson1 ser/de ---
def _serialize_json(value: ImagePullSecrets) -> list:
    import capo_batch.types.image_pull_secret

    out: list = []
    for item in value:
        out.append(capo_batch.types.image_pull_secret._serialize_json(item))
    return out


def _deserialize_json(data: list) -> ImagePullSecrets:
    import capo_batch.types.image_pull_secret

    out: ImagePullSecrets = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.image_pull_secret._deserialize_json(item))
    return out
