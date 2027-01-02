"""Generated from Smithy shape ``com.amazonaws.quicksight#UserIndexCapacityFilter``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_quicksight.errors import SerializationError
from capo_quicksight.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_quicksight.types.capacity_bytes_range_filter
    import capo_quicksight.types.user_name_or_email_filter


class UserIndexCapacityFilterUserNameOrEmailMember(TypedDict, closed=True):
    userNameOrEmail: (
        "capo_quicksight.types.user_name_or_email_filter.UserNameOrEmailFilter"
    )


class UserIndexCapacityFilterTotalCapacityBytesMember(TypedDict, closed=True):
    totalCapacityBytes: (
        "capo_quicksight.types.capacity_bytes_range_filter.CapacityBytesRangeFilter"
    )


UserIndexCapacityFilter: TypeAlias = (
    UserIndexCapacityFilterUserNameOrEmailMember
    | UserIndexCapacityFilterTotalCapacityBytesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: UserIndexCapacityFilter) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UserIndexCapacityFilter: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "userNameOrEmail" in value:
        import capo_quicksight.types.user_name_or_email_filter

        return {
            "userNameOrEmail": capo_quicksight.types.user_name_or_email_filter._serialize_json(
                value["userNameOrEmail"]
            )
        }
    elif "totalCapacityBytes" in value:
        import capo_quicksight.types.capacity_bytes_range_filter

        return {
            "totalCapacityBytes": capo_quicksight.types.capacity_bytes_range_filter._serialize_json(
                value["totalCapacityBytes"]
            )
        }
    else:
        raise SerializationError("UserIndexCapacityFilter: no variant present")
