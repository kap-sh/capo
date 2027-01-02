"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PolicyAttachmentList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.policy_attachment

PolicyAttachmentList: TypeAlias = list[
    "capo_clouddirectory.types.policy_attachment.PolicyAttachment"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PolicyAttachmentList:
    import capo_clouddirectory.types.policy_attachment

    out: PolicyAttachmentList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_clouddirectory.types.policy_attachment._deserialize_json(item))
    return out
