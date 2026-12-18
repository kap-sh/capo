"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#StartInstanceOnboardingJobRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.encryption_config
    import capo_connectcampaignsv2.types.instance_id


class StartInstanceOnboardingJobRequest(TypedDict, closed=True):
    connect_instance_id: "capo_connectcampaignsv2.types.instance_id.InstanceId"
    encryption_config: (
        "capo_connectcampaignsv2.types.encryption_config.EncryptionConfig"
    )


# --- restJson1 ser/de ---
def serialize_json(value: StartInstanceOnboardingJobRequest) -> dict:
    out: dict = {}
    import capo_connectcampaignsv2.types.encryption_config

    out["encryptionConfig"] = (
        capo_connectcampaignsv2.types.encryption_config.serialize_json(
            value["encryption_config"]
        )
    )
    return out


def deserialize_json(data: dict) -> StartInstanceOnboardingJobRequest:
    out: StartInstanceOnboardingJobRequest = {}  # type: ignore[typeddict-item]
    if data.get("connectInstanceId") is not None:
        out["connect_instance_id"] = data["connectInstanceId"]
    else:
        out["connect_instance_id"] = ""
    if data.get("encryptionConfig") is not None:
        import capo_connectcampaignsv2.types.encryption_config

        out["encryption_config"] = (
            capo_connectcampaignsv2.types.encryption_config.deserialize_json(
                data["encryptionConfig"]
            )
        )
    else:
        raise DeserializationError(
            "StartInstanceOnboardingJobRequest.encryption_config required"
        )
    return out
