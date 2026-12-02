"""Generated from Smithy shape ``com.amazonaws.backupexternal#ListAppliancesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_backup_external.types.appliance_list_member_list


class ListAppliancesOutput(TypedDict, closed=True):
    appliances: (
        "capo_backup_external.types.appliance_list_member_list.ApplianceListMemberList"
    )
    """The list of appliance summaries."""
    next_token: NotRequired["str"]
    """The token to use to retrieve the next page of results. If there are no additional results, this value is not returned."""


# --- restJson1 ser/de ---
def serialize_json(value: ListAppliancesOutput) -> dict:
    out: dict = {}
    import capo_backup_external.types.appliance_list_member_list

    out["Appliances"] = (
        capo_backup_external.types.appliance_list_member_list.serialize_json(
            value["appliances"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> ListAppliancesOutput:
    out: ListAppliancesOutput = {}  # type: ignore[typeddict-item]
    if data.get("Appliances") is not None:
        import capo_backup_external.types.appliance_list_member_list

        out["appliances"] = (
            capo_backup_external.types.appliance_list_member_list.deserialize_json(
                data["Appliances"]
            )
        )
    else:
        out["appliances"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
