"""Generated from Smithy shape ``com.amazonaws.datazone#PostTimeSeriesDataPointsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.domain_id
    import capo_datazone.types.entity_id
    import capo_datazone.types.time_series_data_point_form_output_list
    import capo_datazone.types.time_series_entity_type


class PostTimeSeriesDataPointsOutput(TypedDict, closed=True):
    domain_id: NotRequired["capo_datazone.types.domain_id.DomainId"]
    """<p>The ID of the Amazon DataZone domain in which you want to post time series data points.</p>"""
    entity_id: NotRequired["capo_datazone.types.entity_id.EntityId"]
    """<p>The ID of the asset for which you want to post time series data points.</p>"""
    entity_type: NotRequired[
        "capo_datazone.types.time_series_entity_type.TimeSeriesEntityType"
    ]
    """<p>The type of the asset for which you want to post data points.</p>"""
    forms: NotRequired[
        "capo_datazone.types.time_series_data_point_form_output_list.TimeSeriesDataPointFormOutputList"
    ]
    """<p>The forms that contain the data points that you have posted.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PostTimeSeriesDataPointsOutput:
    out: PostTimeSeriesDataPointsOutput = {}  # type: ignore[typeddict-item]
    if data.get("domainId") is not None:
        out["domain_id"] = data["domainId"]
    if data.get("entityId") is not None:
        out["entity_id"] = data["entityId"]
    if data.get("entityType") is not None:
        import capo_datazone.types.time_series_entity_type

        out["entity_type"] = (
            capo_datazone.types.time_series_entity_type._deserialize_json(
                data["entityType"]
            )
        )
    if data.get("forms") is not None:
        import capo_datazone.types.time_series_data_point_form_output_list

        out["forms"] = (
            capo_datazone.types.time_series_data_point_form_output_list._deserialize_json(
                data["forms"]
            )
        )
    return out
