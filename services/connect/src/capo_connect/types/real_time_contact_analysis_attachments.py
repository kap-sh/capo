"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisAttachments``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_attachment

RealTimeContactAnalysisAttachments: TypeAlias = list[
    "capo_connect.types.real_time_contact_analysis_attachment.RealTimeContactAnalysisAttachment"
]


# --- restJson1 ser/de ---
def deserialize_json(data: list) -> RealTimeContactAnalysisAttachments:
    import capo_connect.types.real_time_contact_analysis_attachment

    out: RealTimeContactAnalysisAttachments = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_connect.types.real_time_contact_analysis_attachment.deserialize_json(
                item
            )
        )
    return out
