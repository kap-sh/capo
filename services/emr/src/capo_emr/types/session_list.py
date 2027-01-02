"""Generated from Smithy shape ``com.amazonaws.emr#SessionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.session

SessionList: TypeAlias = list["capo_emr.types.session.Session"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SessionList:
    import capo_emr.types.session

    out: SessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.session._deserialize_aws_json_1_1(item))
    return out
