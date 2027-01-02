"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListOrganizationalUnitsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organizational_unit_info_list


class ListOrganizationalUnitsResponse(TypedDict, closed=True):
    organizational_units: "capo_compute_optimizer_automation.types.organizational_unit_info_list.OrganizationalUnitInfoList"
    """<p> The organizational units and organization root returned in this page of results, including the organization rule mode that applies to each. </p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p> The token to use to retrieve the next page of results. </p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ListOrganizationalUnitsResponse:
    out: ListOrganizationalUnitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnits") is not None:
        import capo_compute_optimizer_automation.types.organizational_unit_info_list

        out["organizational_units"] = (
            capo_compute_optimizer_automation.types.organizational_unit_info_list._deserialize_aws_json_1_0(
                data["organizationalUnits"]
            )
        )
    else:
        out["organizational_units"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ListOrganizationalUnitsResponse:
    out: ListOrganizationalUnitsResponse = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnits") is not None:
        import capo_compute_optimizer_automation.types.organizational_unit_info_list

        out["organizational_units"] = (
            capo_compute_optimizer_automation.types.organizational_unit_info_list._deserialize_cbor(
                data["organizationalUnits"]
            )
        )
    else:
        out["organizational_units"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
