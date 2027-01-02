"""Generated from Smithy shape ``com.amazonaws.devopsagent#SourceAwsOrgUnit``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_devops_agent.types.account_id_list
    import capo_devops_agent.types.org_unit_id


class SourceAwsOrgUnit(TypedDict, closed=True):
    organizational_unit_id: "capo_devops_agent.types.org_unit_id.OrgUnitId"
    """<p>The identifier of the Organizations organizational unit.</p>"""
    account_ids: NotRequired["capo_devops_agent.types.account_id_list.AccountIdList"]
    """<p>The Amazon Web Services account IDs that belong to this organizational unit and are targeted for source monitoring.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SourceAwsOrgUnit) -> dict:
    out: dict = {}
    out["organizationalUnitId"] = value["organizational_unit_id"]
    if "account_ids" in value:
        import capo_devops_agent.types.account_id_list

        out["accountIds"] = capo_devops_agent.types.account_id_list._serialize_json(
            value["account_ids"]
        )
    return out


def _deserialize_json(data: dict) -> SourceAwsOrgUnit:
    out: SourceAwsOrgUnit = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnitId") is not None:
        out["organizational_unit_id"] = data["organizationalUnitId"]
    else:
        out["organizational_unit_id"] = ""
    if data.get("accountIds") is not None:
        import capo_devops_agent.types.account_id_list

        out["account_ids"] = capo_devops_agent.types.account_id_list._deserialize_json(
            data["accountIds"]
        )
    return out
