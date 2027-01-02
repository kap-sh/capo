"""Generated from Smithy shape ``com.amazonaws.directoryservice#RegionDescription``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_directory_service.types.desired_number_of_domain_controllers
    import capo_directory_service.types.directory_id
    import capo_directory_service.types.directory_stage
    import capo_directory_service.types.directory_vpc_settings
    import capo_directory_service.types.last_updated_date_time
    import capo_directory_service.types.launch_time
    import capo_directory_service.types.region_name
    import capo_directory_service.types.region_type
    import capo_directory_service.types.state_last_updated_date_time


class RegionDescription(TypedDict, closed=True):
    directory_id: NotRequired["capo_directory_service.types.directory_id.DirectoryId"]
    """<p>The identifier of the directory.</p>"""
    region_name: NotRequired["capo_directory_service.types.region_name.RegionName"]
    """<p>The name of the Region. For example, <code>us-east-1</code>.</p>"""
    region_type: NotRequired["capo_directory_service.types.region_type.RegionType"]
    """<p>Specifies whether the Region is the primary Region or an additional Region.</p>"""
    status: NotRequired["capo_directory_service.types.directory_stage.DirectoryStage"]
    """<p>The status of the replication process for the specified Region.</p>"""
    vpc_settings: NotRequired[
        "capo_directory_service.types.directory_vpc_settings.DirectoryVpcSettings"
    ]
    desired_number_of_domain_controllers: NotRequired[
        "capo_directory_service.types.desired_number_of_domain_controllers.DesiredNumberOfDomainControllers"
    ]
    """<p>The desired number of domain controllers in the specified Region for the specified directory.</p>"""
    launch_time: NotRequired["capo_directory_service.types.launch_time.LaunchTime"]
    """<p>Specifies when the Region replication began.</p>"""
    status_last_updated_date_time: NotRequired[
        "capo_directory_service.types.state_last_updated_date_time.StateLastUpdatedDateTime"
    ]
    """<p>The date and time that the Region status was last updated.</p>"""
    last_updated_date_time: NotRequired[
        "capo_directory_service.types.last_updated_date_time.LastUpdatedDateTime"
    ]
    """<p>The date and time that the Region description was last updated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RegionDescription:
    out: RegionDescription = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("RegionType") is not None:
        import capo_directory_service.types.region_type

        out["region_type"] = (
            capo_directory_service.types.region_type._deserialize_aws_json_1_1(
                data["RegionType"]
            )
        )
    if data.get("Status") is not None:
        import capo_directory_service.types.directory_stage

        out["status"] = (
            capo_directory_service.types.directory_stage._deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    if data.get("VpcSettings") is not None:
        import capo_directory_service.types.directory_vpc_settings

        out["vpc_settings"] = (
            capo_directory_service.types.directory_vpc_settings._deserialize_aws_json_1_1(
                data["VpcSettings"]
            )
        )
    if data.get("DesiredNumberOfDomainControllers") is not None:
        out["desired_number_of_domain_controllers"] = data[
            "DesiredNumberOfDomainControllers"
        ]
    if data.get("LaunchTime") is not None:
        import capo_directory_service.types.launch_time

        out["launch_time"] = (
            capo_directory_service.types.launch_time._deserialize_aws_json_1_1(
                data["LaunchTime"]
            )
        )
    if data.get("StatusLastUpdatedDateTime") is not None:
        import capo_directory_service.types.state_last_updated_date_time

        out["status_last_updated_date_time"] = (
            capo_directory_service.types.state_last_updated_date_time._deserialize_aws_json_1_1(
                data["StatusLastUpdatedDateTime"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_aws_json_1_1(
                data["LastUpdatedDateTime"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> RegionDescription:
    out: RegionDescription = {}  # type: ignore[typeddict-item]
    if data.get("DirectoryId") is not None:
        out["directory_id"] = data["DirectoryId"]
    if data.get("RegionName") is not None:
        out["region_name"] = data["RegionName"]
    if data.get("RegionType") is not None:
        import capo_directory_service.types.region_type

        out["region_type"] = capo_directory_service.types.region_type._deserialize_cbor(
            data["RegionType"]
        )
    if data.get("Status") is not None:
        import capo_directory_service.types.directory_stage

        out["status"] = capo_directory_service.types.directory_stage._deserialize_cbor(
            data["Status"]
        )
    if data.get("VpcSettings") is not None:
        import capo_directory_service.types.directory_vpc_settings

        out["vpc_settings"] = (
            capo_directory_service.types.directory_vpc_settings._deserialize_cbor(
                data["VpcSettings"]
            )
        )
    if data.get("DesiredNumberOfDomainControllers") is not None:
        out["desired_number_of_domain_controllers"] = data[
            "DesiredNumberOfDomainControllers"
        ]
    if data.get("LaunchTime") is not None:
        import capo_directory_service.types.launch_time

        out["launch_time"] = capo_directory_service.types.launch_time._deserialize_cbor(
            data["LaunchTime"]
        )
    if data.get("StatusLastUpdatedDateTime") is not None:
        import capo_directory_service.types.state_last_updated_date_time

        out["status_last_updated_date_time"] = (
            capo_directory_service.types.state_last_updated_date_time._deserialize_cbor(
                data["StatusLastUpdatedDateTime"]
            )
        )
    if data.get("LastUpdatedDateTime") is not None:
        import capo_directory_service.types.last_updated_date_time

        out["last_updated_date_time"] = (
            capo_directory_service.types.last_updated_date_time._deserialize_cbor(
                data["LastUpdatedDateTime"]
            )
        )
    return out
