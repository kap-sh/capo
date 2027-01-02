"""Generated from Smithy shape ``com.amazonaws.connect#RealTimeContactAnalysisMatchedDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.real_time_contact_analysis_category_details
    import capo_connect.types.real_time_contact_analysis_category_name

RealTimeContactAnalysisMatchedDetails: TypeAlias = dict[
    "capo_connect.types.real_time_contact_analysis_category_name.RealTimeContactAnalysisCategoryName",
    "capo_connect.types.real_time_contact_analysis_category_details.RealTimeContactAnalysisCategoryDetails",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RealTimeContactAnalysisMatchedDetails:
    out: RealTimeContactAnalysisMatchedDetails = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_connect.types.real_time_contact_analysis_category_details

        out[key] = (
            capo_connect.types.real_time_contact_analysis_category_details._deserialize_json(
                value
            )
        )
    return out
