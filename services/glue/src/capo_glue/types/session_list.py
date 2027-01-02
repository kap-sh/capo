"""Generated from Smithy shape ``com.amazonaws.glue#SessionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.session

SessionList: TypeAlias = list["capo_glue.types.session.Session"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SessionList:
    import capo_glue.types.session

    out: SessionList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.session._deserialize_aws_json_1_1(item))
    return out
