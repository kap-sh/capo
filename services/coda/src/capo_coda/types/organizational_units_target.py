"""Generated from Smithy shape ``com.amazonaws.coda#OrganizationalUnitsTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_coda.types.account_id
    import capo_coda.types.organizational_unit_id_list


class OrganizationalUnitsTarget(TypedDict, closed=True):
    management_account_id: "capo_coda.types.account_id.AccountId"
    """<p>The account ID of the organization's management account. The delegation can be accepted only from this account.</p>"""
    organizational_unit_ids: (
        "capo_coda.types.organizational_unit_id_list.OrganizationalUnitIdList"
    )
    """<p>The IDs of the organizational units (OUs) that the delegation targets. Specify at least one, each only once. Every OU must belong to the organization whose management account is <code>ManagementAccountId</code>; otherwise, the delegation cannot be accepted.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationalUnitsTarget) -> dict:
    out: dict = {}
    out["ManagementAccountId"] = value["management_account_id"]
    import capo_coda.types.organizational_unit_id_list

    out["OrganizationalUnitIds"] = (
        capo_coda.types.organizational_unit_id_list._serialize_aws_json_1_0(
            value["organizational_unit_ids"]
        )
    )
    return out


def _deserialize_aws_json_1_0(data: dict) -> OrganizationalUnitsTarget:
    out: OrganizationalUnitsTarget = {}  # type: ignore[typeddict-item]
    if data.get("ManagementAccountId") is not None:
        out["management_account_id"] = data["ManagementAccountId"]
    else:
        out["management_account_id"] = ""
    if data.get("OrganizationalUnitIds") is not None:
        import capo_coda.types.organizational_unit_id_list

        out["organizational_unit_ids"] = (
            capo_coda.types.organizational_unit_id_list._deserialize_aws_json_1_0(
                data["OrganizationalUnitIds"]
            )
        )
    else:
        out["organizational_unit_ids"] = []
    return out
