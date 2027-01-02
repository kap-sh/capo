"""Generated from Smithy shape ``com.amazonaws.deadline#RegionalJobAttachmentSettings``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_deadline.types.regional_job_attachment_setting

RegionalJobAttachmentSettings: TypeAlias = list[
    "capo_deadline.types.regional_job_attachment_setting.RegionalJobAttachmentSetting"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RegionalJobAttachmentSettings) -> list:
    import capo_deadline.types.regional_job_attachment_setting

    out: list = []
    for item in value:
        out.append(
            capo_deadline.types.regional_job_attachment_setting._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> RegionalJobAttachmentSettings:
    import capo_deadline.types.regional_job_attachment_setting

    out: RegionalJobAttachmentSettings = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_deadline.types.regional_job_attachment_setting._deserialize_json(item)
        )
    return out
