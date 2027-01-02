"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ModifyInstanceProfileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.instance_profile


class ModifyInstanceProfileResponse(TypedDict, closed=True):
    instance_profile: NotRequired[
        "capo_database_migration_service.types.instance_profile.InstanceProfile"
    ]
    """<p>The instance profile that was modified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ModifyInstanceProfileResponse:
    out: ModifyInstanceProfileResponse = {}  # type: ignore[typeddict-item]
    if data.get("InstanceProfile") is not None:
        import capo_database_migration_service.types.instance_profile

        out["instance_profile"] = (
            capo_database_migration_service.types.instance_profile._deserialize_aws_json_1_1(
                data["InstanceProfile"]
            )
        )
    return out
