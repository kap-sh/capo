"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#RestrictedPeriods``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connectcampaignsv2.errors import DeserializationError, SerializationError
from capo_connectcampaignsv2.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.restricted_period_list


class RestrictedPeriodsRestrictedPeriodListMember(TypedDict, closed=True):
    restrictedPeriodList: (
        "capo_connectcampaignsv2.types.restricted_period_list.RestrictedPeriodList"
    )


RestrictedPeriods: TypeAlias = (
    RestrictedPeriodsRestrictedPeriodListMember | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RestrictedPeriods) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RestrictedPeriods: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "restrictedPeriodList" in value:
        import capo_connectcampaignsv2.types.restricted_period_list

        return {
            "restrictedPeriodList": capo_connectcampaignsv2.types.restricted_period_list._serialize_json(
                value["restrictedPeriodList"]
            )
        }
    else:
        raise SerializationError("RestrictedPeriods: no variant present")


def _deserialize_json(data: dict) -> RestrictedPeriods:
    if data.get("restrictedPeriodList") is not None:
        import capo_connectcampaignsv2.types.restricted_period_list

        return {
            "restrictedPeriodList": capo_connectcampaignsv2.types.restricted_period_list._deserialize_json(
                data["restrictedPeriodList"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RestrictedPeriods: no recognized variant key")
