"""Generated from Smithy shape ``com.amazonaws.glue#ViewRepresentationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_glue.types.view_representation

ViewRepresentationList: TypeAlias = list[
    "capo_glue.types.view_representation.ViewRepresentation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ViewRepresentationList:
    import capo_glue.types.view_representation

    out: ViewRepresentationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_glue.types.view_representation._deserialize_aws_json_1_1(item))
    return out
