"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorFeatureConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.detector_additional_configuration_results
    import capo_guardduty.types.detector_feature_result
    import capo_guardduty.types.feature_status
    import capo_guardduty.types.managed_by
    import capo_guardduty.types.timestamp


class DetectorFeatureConfigurationResult(TypedDict, closed=True):
    name: NotRequired[
        "capo_guardduty.types.detector_feature_result.DetectorFeatureResult"
    ]
    """<p>Indicates the name of the feature that can be enabled for the detector.</p>"""
    status: NotRequired["capo_guardduty.types.feature_status.FeatureStatus"]
    """<p>Indicates the status of the feature that is enabled for the detector.</p>"""
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the feature object was updated.</p>"""
    additional_configuration: NotRequired[
        "capo_guardduty.types.detector_additional_configuration_results.DetectorAdditionalConfigurationResults"
    ]
    """<p>Additional configuration for a resource.</p>"""
    managed_by: NotRequired["capo_guardduty.types.managed_by.ManagedBy"]
    """<p>Indicates what manages the feature. A value of <code>GUARDDUTY_POLICY</code> means a GuardDuty policy manages the feature.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorFeatureConfigurationResult:
    out: DetectorFeatureConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_guardduty.types.detector_feature_result

        out["name"] = capo_guardduty.types.detector_feature_result._deserialize_json(
            data["name"]
        )
    if data.get("status") is not None:
        import capo_guardduty.types.feature_status

        out["status"] = capo_guardduty.types.feature_status._deserialize_json(
            data["status"]
        )
    if data.get("updatedAt") is not None:
        import capo_guardduty.types.timestamp

        out["updated_at"] = capo_guardduty.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("additionalConfiguration") is not None:
        import capo_guardduty.types.detector_additional_configuration_results

        out["additional_configuration"] = (
            capo_guardduty.types.detector_additional_configuration_results._deserialize_json(
                data["additionalConfiguration"]
            )
        )
    if data.get("managedBy") is not None:
        import capo_guardduty.types.managed_by

        out["managed_by"] = capo_guardduty.types.managed_by._deserialize_json(
            data["managedBy"]
        )
    return out
