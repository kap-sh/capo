"""Generated from Smithy shape ``com.amazonaws.artifact#ResponseVersionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_artifact.types.response_version

ResponseVersionList: TypeAlias = list[
    "capo_artifact.types.response_version.ResponseVersion"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> ResponseVersionList:
    import capo_artifact.types.response_version

    out: ResponseVersionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_artifact.types.response_version._deserialize_json(item))
    return out
