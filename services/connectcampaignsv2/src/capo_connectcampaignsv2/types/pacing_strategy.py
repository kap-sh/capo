"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#PacingStrategy``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError, SerializationError
from capo_connectcampaignsv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.abandonment_rate_pacing_config


class PacingStrategyAbandonmentRateMember(TypedDict, closed=True):
    abandonmentRate: "capo_connectcampaignsv2.types.abandonment_rate_pacing_config.AbandonmentRatePacingConfig"


PacingStrategy: TypeAlias = PacingStrategyAbandonmentRateMember | UnknownUnionMember


# --- restJson1 ser/de ---
def _serialize_json(value: PacingStrategy) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"PacingStrategy: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "abandonmentRate" in value:
        import capo_connectcampaignsv2.types.abandonment_rate_pacing_config

        return {
            "abandonmentRate": capo_connectcampaignsv2.types.abandonment_rate_pacing_config._serialize_json(
                value["abandonmentRate"]
            )
        }
    else:
        raise SerializationError("PacingStrategy: no variant present")


def _deserialize_json(data: dict) -> PacingStrategy:
    if data.get("abandonmentRate") is not None:
        import capo_connectcampaignsv2.types.abandonment_rate_pacing_config

        return {
            "abandonmentRate": capo_connectcampaignsv2.types.abandonment_rate_pacing_config._deserialize_json(
                data["abandonmentRate"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("PacingStrategy: no recognized variant key")
