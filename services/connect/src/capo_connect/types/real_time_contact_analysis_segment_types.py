"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisSegmentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_segment_type

RealTimeContactAnalysisSegmentTypes: TypeAlias = list[
    "capo_connect.types.real_time_contact_analysis_segment_type.RealTimeContactAnalysisSegmentType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RealTimeContactAnalysisSegmentTypes) -> list:
    import capo_connect.types.real_time_contact_analysis_segment_type

    out: list = []
    for item in value:
        out.append(
            capo_connect.types.real_time_contact_analysis_segment_type._serialize_json(
                item
            )
        )
    return out
