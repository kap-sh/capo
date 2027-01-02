"""Generated from Smithy shape ``com.amazonaws.guardduty#GetDetectorResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.data_source_configurations_result
    import capo_guardduty.types.detector_feature_configurations_results
    import capo_guardduty.types.detector_status
    import capo_guardduty.types.finding_publishing_frequency
    import capo_guardduty.types.string
    import capo_guardduty.types.tag_map


class GetDetectorResponse(TypedDict, closed=True):
    created_at: NotRequired["capo_guardduty.types.string.String"]
    """<p>The timestamp of when the detector was created.</p>"""
    finding_publishing_frequency: NotRequired[
        "capo_guardduty.types.finding_publishing_frequency.FindingPublishingFrequency"
    ]
    """<p>The publishing frequency of the finding.</p>"""
    service_role: NotRequired["capo_guardduty.types.string.String"]
    """<p>The GuardDuty service role.</p>"""
    status: NotRequired["capo_guardduty.types.detector_status.DetectorStatus"]
    """<p>The detector status.</p>"""
    updated_at: NotRequired["capo_guardduty.types.string.String"]
    """<p>The last-updated timestamp for the detector.</p>"""
    data_sources: NotRequired[
        "capo_guardduty.types.data_source_configurations_result.DataSourceConfigurationsResult"
    ]
    """<p>Describes which data sources are enabled for the detector.</p>"""
    tags: NotRequired["capo_guardduty.types.tag_map.TagMap"]
    """<p>The tags of the detector resource.</p>"""
    features: NotRequired[
        "capo_guardduty.types.detector_feature_configurations_results.DetectorFeatureConfigurationsResults"
    ]
    """<p>Describes the features that have been enabled for the detector.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDetectorResponse:
    out: GetDetectorResponse = {}  # type: ignore[typeddict-item]
    if data.get("createdAt") is not None:
        out["created_at"] = data["createdAt"]
    if data.get("findingPublishingFrequency") is not None:
        import capo_guardduty.types.finding_publishing_frequency

        out["finding_publishing_frequency"] = (
            capo_guardduty.types.finding_publishing_frequency._deserialize_json(
                data["findingPublishingFrequency"]
            )
        )
    if data.get("serviceRole") is not None:
        out["service_role"] = data["serviceRole"]
    if data.get("status") is not None:
        import capo_guardduty.types.detector_status

        out["status"] = capo_guardduty.types.detector_status._deserialize_json(
            data["status"]
        )
    if data.get("updatedAt") is not None:
        out["updated_at"] = data["updatedAt"]
    if data.get("dataSources") is not None:
        import capo_guardduty.types.data_source_configurations_result

        out["data_sources"] = (
            capo_guardduty.types.data_source_configurations_result._deserialize_json(
                data["dataSources"]
            )
        )
    if data.get("tags") is not None:
        import capo_guardduty.types.tag_map

        out["tags"] = capo_guardduty.types.tag_map._deserialize_json(data["tags"])
    if data.get("features") is not None:
        import capo_guardduty.types.detector_feature_configurations_results

        out["features"] = (
            capo_guardduty.types.detector_feature_configurations_results._deserialize_json(
                data["features"]
            )
        )
    return out
