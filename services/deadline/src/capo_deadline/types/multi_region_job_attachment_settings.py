"""Generated from Smithy shape ``com.amazonaws.deadline#MultiRegionJobAttachmentSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.regional_job_attachment_settings


class MultiRegionJobAttachmentSettings(TypedDict, closed=True):
    regions: "capo_deadline.types.regional_job_attachment_settings.RegionalJobAttachmentSettings"
    """The per-Region job attachment storage settings. When the queue is associated with a multi-Region fleet, every additional Region of the fleet must have an entry."""


# --- restJson1 ser/de ---
def _serialize_json(value: MultiRegionJobAttachmentSettings) -> dict:
    out: dict = {}
    import capo_deadline.types.regional_job_attachment_settings

    out["regions"] = (
        capo_deadline.types.regional_job_attachment_settings._serialize_json(
            value["regions"]
        )
    )
    return out


def _deserialize_json(data: dict) -> MultiRegionJobAttachmentSettings:
    out: MultiRegionJobAttachmentSettings = {}  # type: ignore[typeddict-item]
    if data.get("regions") is not None:
        import capo_deadline.types.regional_job_attachment_settings

        out["regions"] = (
            capo_deadline.types.regional_job_attachment_settings._deserialize_json(
                data["regions"]
            )
        )
    else:
        out["regions"] = []
    return out
