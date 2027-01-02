"""Generated from Smithy shape ``com.amazonaws.acm#AccountScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.account_id_list
    import capo_acm.types.account_scope_mode
    import capo_acm.types.organizational_unit_id_list


class AccountScope(TypedDict, closed=True):
    mode: "capo_acm.types.account_scope_mode.AccountScopeMode"
    """How AccountIds and OrganizationalUnitIds are applied."""
    organizational_unit_ids: NotRequired[
        "capo_acm.types.organizational_unit_id_list.OrganizationalUnitIdList"
    ]
    """The organizational units to include or exclude."""
    account_ids: NotRequired["capo_acm.types.account_id_list.AccountIdList"]
    """The accounts to include or exclude."""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AccountScope) -> dict:
    out: dict = {}
    import capo_acm.types.account_scope_mode

    out["Mode"] = capo_acm.types.account_scope_mode._serialize_aws_json_1_1(
        value["mode"]
    )
    if "organizational_unit_ids" in value:
        import capo_acm.types.organizational_unit_id_list

        out["OrganizationalUnitIds"] = (
            capo_acm.types.organizational_unit_id_list._serialize_aws_json_1_1(
                value["organizational_unit_ids"]
            )
        )
    if "account_ids" in value:
        import capo_acm.types.account_id_list

        out["AccountIds"] = capo_acm.types.account_id_list._serialize_aws_json_1_1(
            value["account_ids"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AccountScope:
    out: AccountScope = {}  # type: ignore[typeddict-item]
    if data.get("Mode") is not None:
        import capo_acm.types.account_scope_mode

        out["mode"] = capo_acm.types.account_scope_mode._deserialize_aws_json_1_1(
            data["Mode"]
        )
    else:
        import typing

        out["mode"] = typing.cast(
            "capo_acm.types.account_scope_mode.AccountScopeMode", ""
        )
    if data.get("OrganizationalUnitIds") is not None:
        import capo_acm.types.organizational_unit_id_list

        out["organizational_unit_ids"] = (
            capo_acm.types.organizational_unit_id_list._deserialize_aws_json_1_1(
                data["OrganizationalUnitIds"]
            )
        )
    if data.get("AccountIds") is not None:
        import capo_acm.types.account_id_list

        out["account_ids"] = capo_acm.types.account_id_list._deserialize_aws_json_1_1(
            data["AccountIds"]
        )
    return out
