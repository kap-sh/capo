"""Generated from Smithy shape ``com.amazonaws.appmonetization#AppQuotaConfig``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError, SerializationError
from capo_appmonetization.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_appmonetization.types.app_quota
    import capo_appmonetization.types.app_tiered_quota


class AppQuotaConfigFlatMember(TypedDict, closed=True):
    flat: "capo_appmonetization.types.app_quota.AppQuota"


class AppQuotaConfigTieredMember(TypedDict, closed=True):
    tiered: "capo_appmonetization.types.app_tiered_quota.AppTieredQuota"


AppQuotaConfig: TypeAlias = (
    AppQuotaConfigFlatMember | AppQuotaConfigTieredMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: AppQuotaConfig) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"AppQuotaConfig: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "flat" in value:
        import capo_appmonetization.types.app_quota

        return {
            "flat": capo_appmonetization.types.app_quota._serialize_json(value["flat"])
        }
    elif "tiered" in value:
        import capo_appmonetization.types.app_tiered_quota

        return {
            "tiered": capo_appmonetization.types.app_tiered_quota._serialize_json(
                value["tiered"]
            )
        }
    else:
        raise SerializationError("AppQuotaConfig: no variant present")


def _deserialize_json(data: dict) -> AppQuotaConfig:
    if data.get("flat") is not None:
        import capo_appmonetization.types.app_quota

        return {
            "flat": capo_appmonetization.types.app_quota._deserialize_json(data["flat"])
        }
    elif data.get("tiered") is not None:
        import capo_appmonetization.types.app_tiered_quota

        return {
            "tiered": capo_appmonetization.types.app_tiered_quota._deserialize_json(
                data["tiered"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("AppQuotaConfig: no recognized variant key")
