"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#Subnet``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.availability_zone
    import capo_database_migration_service.types.string


class Subnet(TypedDict, closed=True):
    subnet_identifier: NotRequired[
        "capo_database_migration_service.types.string.String"
    ]
    """<p>The subnet identifier.</p>"""
    subnet_availability_zone: NotRequired[
        "capo_database_migration_service.types.availability_zone.AvailabilityZone"
    ]
    """<p>The Availability Zone of the subnet.</p>"""
    subnet_status: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The status of the subnet.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Subnet:
    out: Subnet = {}  # type: ignore[typeddict-item]
    if data.get("SubnetIdentifier") is not None:
        out["subnet_identifier"] = data["SubnetIdentifier"]
    if data.get("SubnetAvailabilityZone") is not None:
        import capo_database_migration_service.types.availability_zone

        out["subnet_availability_zone"] = (
            capo_database_migration_service.types.availability_zone._deserialize_aws_json_1_1(
                data["SubnetAvailabilityZone"]
            )
        )
    if data.get("SubnetStatus") is not None:
        out["subnet_status"] = data["SubnetStatus"]
    return out
