"""Generated from Smithy shape ``com.amazonaws.datazone#AssetListingItemAdditionalAttributes``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.forms
    import capo_datazone.types.match_rationale
    import capo_datazone.types.time_series_data_point_summary_form_output_list


class AssetListingItemAdditionalAttributes(TypedDict, closed=True):
    forms: NotRequired["capo_datazone.types.forms.Forms"]
    """<p>The metadata forms that form additional attributes of the metadata asset.</p>"""
    match_rationale: NotRequired["capo_datazone.types.match_rationale.MatchRationale"]
    """<p>List of rationales indicating why this item was matched by search.</p>"""
    latest_time_series_data_point_forms: NotRequired[
        "capo_datazone.types.time_series_data_point_summary_form_output_list.TimeSeriesDataPointSummaryFormOutputList"
    ]
    """<p>The latest time series data points forms included in the additional attributes of an asset.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetListingItemAdditionalAttributes:
    out: AssetListingItemAdditionalAttributes = {}  # type: ignore[typeddict-item]
    if data.get("forms") is not None:
        out["forms"] = data["forms"]
    if data.get("matchRationale") is not None:
        import capo_datazone.types.match_rationale

        out["match_rationale"] = capo_datazone.types.match_rationale._deserialize_json(
            data["matchRationale"]
        )
    if data.get("latestTimeSeriesDataPointForms") is not None:
        import capo_datazone.types.time_series_data_point_summary_form_output_list

        out["latest_time_series_data_point_forms"] = (
            capo_datazone.types.time_series_data_point_summary_form_output_list._deserialize_json(
                data["latestTimeSeriesDataPointForms"]
            )
        )
    return out
