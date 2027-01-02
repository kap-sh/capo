"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#InstanceConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.encryption_config
    import capo_connectcampaignsv2.types.instance_id
    import capo_connectcampaignsv2.types.service_linked_role_arn


class InstanceConfig(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    service_linked_role_arn: (
        "capo_connectcampaignsv2.types.service_linked_role_arn.ServiceLinkedRoleArn"
    )
    encryption_config: (
        "capo_connectcampaignsv2.types.encryption_config.EncryptionConfig"
    )


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InstanceConfig:
    out: InstanceConfig = {}  # type: ignore[typeddict-item]
    if data.get("connectInstanceId") is not None:
        out["connect_instance_id"] = data["connectInstanceId"]
    else:
        out["connect_instance_id"] = ""
    if data.get("serviceLinkedRoleArn") is not None:
        out["service_linked_role_arn"] = data["serviceLinkedRoleArn"]
    else:
        out["service_linked_role_arn"] = ""
    if data.get("encryptionConfig") is not None:
        import capo_connectcampaignsv2.types.encryption_config

        out["encryption_config"] = (
            capo_connectcampaignsv2.types.encryption_config._deserialize_json(
                data["encryptionConfig"]
            )
        )
    else:
        raise DeserializationError("InstanceConfig.encryption_config required")
    return out
