"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#StartInstanceOnboardingJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.encryption_config
    import capo_connectcampaignsv2.types.instance_id


class StartInstanceOnboardingJobRequest(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    encryption_config: (
        "capo_connectcampaignsv2.types.encryption_config.EncryptionConfig"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: StartInstanceOnboardingJobRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.encryption_config

    out["encryptionConfig"] = (
        capo_connectcampaignsv2.types.encryption_config._serialize_json(
            value["encryption_config"]
        )
    )
    return out
