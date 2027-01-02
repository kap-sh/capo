"""Generated from Smithy shape ``com.amazonaws.emr#ListStudiosOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.marker
    import capo_emr.types.studio_summary_list


class ListStudiosOutput(TypedDict, closed=True):
    studios: NotRequired["capo_emr.types.studio_summary_list.StudioSummaryList"]
    """<p>The list of Studio summary objects.</p>"""
    marker: NotRequired["capo_emr.types.marker.Marker"]
    """<p>The pagination token that indicates the next set of results to retrieve.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListStudiosOutput:
    out: ListStudiosOutput = {}  # type: ignore[typeddict-item]
    if data.get("Studios") is not None:
        import capo_emr.types.studio_summary_list

        out["studios"] = capo_emr.types.studio_summary_list._deserialize_aws_json_1_1(
            data["Studios"]
        )
    if data.get("Marker") is not None:
        out["marker"] = data["Marker"]
    return out
