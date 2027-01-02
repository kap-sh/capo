"""Generated from Smithy shape ``com.amazonaws.quicksight#UserIndexCapacity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.integer_value
    import capo_quicksight.types.long_value


class UserIndexCapacity(TypedDict, closed=True):
    user_arn: NotRequired["str"]
    """<p>The ARN of the user.</p>"""
    user_name: NotRequired["str"]
    """<p>The username of the user.</p>"""
    email: NotRequired["str"]
    """<p>The email address of the user.</p>"""
    role: NotRequired["str"]
    """<p>The role of the user.</p>"""
    total_capacity_bytes: NotRequired["capo_quicksight.types.long_value.LongValue"]
    """<p>The total index capacity consumed by the user in bytes.</p>"""
    total_kb_capacity_bytes: NotRequired["capo_quicksight.types.long_value.LongValue"]
    """<p>The total index capacity consumed by the user's knowledge bases in bytes.</p>"""
    total_space_capacity_bytes: NotRequired[
        "capo_quicksight.types.long_value.LongValue"
    ]
    """<p>The total index capacity consumed by the user's spaces in bytes.</p>"""
    kb_count: NotRequired["capo_quicksight.types.integer_value.IntegerValue"]
    """<p>The number of knowledge bases owned by the user.</p>"""
    space_count: NotRequired["capo_quicksight.types.integer_value.IntegerValue"]
    """<p>The number of spaces owned by the user.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UserIndexCapacity:
    out: UserIndexCapacity = {}  # type: ignore[typeddict-item]
    if data.get("userArn") is not None:
        out["user_arn"] = data["userArn"]
    if data.get("userName") is not None:
        out["user_name"] = data["userName"]
    if data.get("email") is not None:
        out["email"] = data["email"]
    if data.get("role") is not None:
        out["role"] = data["role"]
    if data.get("totalCapacityBytes") is not None:
        out["total_capacity_bytes"] = data["totalCapacityBytes"]
    if data.get("totalKBCapacityBytes") is not None:
        out["total_kb_capacity_bytes"] = data["totalKBCapacityBytes"]
    if data.get("totalSpaceCapacityBytes") is not None:
        out["total_space_capacity_bytes"] = data["totalSpaceCapacityBytes"]
    if data.get("kbCount") is not None:
        out["kb_count"] = data["kbCount"]
    if data.get("spaceCount") is not None:
        out["space_count"] = data["spaceCount"]
    return out
