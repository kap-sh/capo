"""Generated from Smithy shape ``com.amazonaws.codecommit#CommitObjectsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codecommit.types.commit

CommitObjectsList: TypeAlias = list["capo_codecommit.types.commit.Commit"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> CommitObjectsList:
    import capo_codecommit.types.commit

    out: CommitObjectsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codecommit.types.commit._deserialize_aws_json_1_1(item))
    return out
