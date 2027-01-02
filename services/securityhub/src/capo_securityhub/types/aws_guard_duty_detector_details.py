"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsGuardDutyDetectorDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.aws_guard_duty_detector_data_sources_details
    import capo_securityhub.types.aws_guard_duty_detector_features_list
    import capo_securityhub.types.non_empty_string


class AwsGuardDutyDetectorDetails(TypedDict, closed=True):
    data_sources: NotRequired[
        "capo_securityhub.types.aws_guard_duty_detector_data_sources_details.AwsGuardDutyDetectorDataSourcesDetails"
    ]
    """<p> Describes which data sources are activated for the detector. </p>"""
    features: NotRequired[
        "capo_securityhub.types.aws_guard_duty_detector_features_list.AwsGuardDutyDetectorFeaturesList"
    ]
    """<p> Describes which features are activated for the detector. </p>"""
    finding_publishing_frequency: NotRequired[
        "capo_securityhub.types.non_empty_string.NonEmptyString"
    ]
    """<p> The publishing frequency of the finding. </p>"""
    service_role: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The GuardDuty service role. </p>"""
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> The activation status of the detector. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsGuardDutyDetectorDetails) -> dict:
    out: dict = {}
    if "data_sources" in value:
        import capo_securityhub.types.aws_guard_duty_detector_data_sources_details

        out["DataSources"] = (
            capo_securityhub.types.aws_guard_duty_detector_data_sources_details._serialize_json(
                value["data_sources"]
            )
        )
    if "features" in value:
        import capo_securityhub.types.aws_guard_duty_detector_features_list

        out["Features"] = (
            capo_securityhub.types.aws_guard_duty_detector_features_list._serialize_json(
                value["features"]
            )
        )
    if "finding_publishing_frequency" in value:
        out["FindingPublishingFrequency"] = value["finding_publishing_frequency"]
    if "service_role" in value:
        out["ServiceRole"] = value["service_role"]
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> AwsGuardDutyDetectorDetails:
    out: AwsGuardDutyDetectorDetails = {}  # type: ignore[typeddict-item]
    if data.get("DataSources") is not None:
        import capo_securityhub.types.aws_guard_duty_detector_data_sources_details

        out["data_sources"] = (
            capo_securityhub.types.aws_guard_duty_detector_data_sources_details._deserialize_json(
                data["DataSources"]
            )
        )
    if data.get("Features") is not None:
        import capo_securityhub.types.aws_guard_duty_detector_features_list

        out["features"] = (
            capo_securityhub.types.aws_guard_duty_detector_features_list._deserialize_json(
                data["Features"]
            )
        )
    if data.get("FindingPublishingFrequency") is not None:
        out["finding_publishing_frequency"] = data["FindingPublishingFrequency"]
    if data.get("ServiceRole") is not None:
        out["service_role"] = data["ServiceRole"]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out
