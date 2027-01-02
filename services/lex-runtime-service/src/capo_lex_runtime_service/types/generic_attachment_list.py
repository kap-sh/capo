"""Generated from Smithy shape ``com.amazonaws.lexruntimeservice#genericAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_lex_runtime_service.types.generic_attachment

genericAttachmentList: TypeAlias = list[
    "capo_lex_runtime_service.types.generic_attachment.GenericAttachment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> genericAttachmentList:
    import capo_lex_runtime_service.types.generic_attachment

    out: genericAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_lex_runtime_service.types.generic_attachment._deserialize_json(item)
        )
    return out
