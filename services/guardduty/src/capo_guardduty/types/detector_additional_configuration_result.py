"""Generated from Smithy shape ``com.amazonaws.guardduty#DetectorAdditionalConfigurationResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_guardduty.types.feature_additional_configuration
    import capo_guardduty.types.feature_status
    import capo_guardduty.types.managed_by
    import capo_guardduty.types.timestamp


class DetectorAdditionalConfigurationResult(TypedDict, closed=True):
    name: NotRequired[
        "capo_guardduty.types.feature_additional_configuration.FeatureAdditionalConfiguration"
    ]
    """<p>Name of the additional configuration.</p>"""
    status: NotRequired["capo_guardduty.types.feature_status.FeatureStatus"]
    """<p>Status of the additional configuration.</p>"""
    updated_at: NotRequired["capo_guardduty.types.timestamp.Timestamp"]
    """<p>The timestamp at which the additional configuration was last updated. This is in UTC format.</p>"""
    managed_by: NotRequired["capo_guardduty.types.managed_by.ManagedBy"]
    """<p>Indicates what manages the additional configuration. A value of <code>GUARDDUTY_POLICY</code> means a GuardDuty policy manages the additional configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DetectorAdditionalConfigurationResult:
    out: DetectorAdditionalConfigurationResult = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        import capo_guardduty.types.feature_additional_configuration

        out["name"] = (
            capo_guardduty.types.feature_additional_configuration._deserialize_json(
                data["name"]
            )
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
    if data.get("managedBy") is not None:
        import capo_guardduty.types.managed_by

        out["managed_by"] = capo_guardduty.types.managed_by._deserialize_json(
            data["managedBy"]
        )
    return out
