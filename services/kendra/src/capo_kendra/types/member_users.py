"""Generated from Smithy shape ``com.amazonaws.kendra#MemberUsers``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.member_user

MemberUsers: TypeAlias = list["capo_kendra.types.member_user.MemberUser"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: MemberUsers) -> list:
    import capo_kendra.types.member_user

    out: list = []
    for item in value:
        out.append(capo_kendra.types.member_user._serialize_aws_json_1_1(item))
    return out
