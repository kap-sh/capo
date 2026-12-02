"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#ListOrganizationalUnitsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.next_token
    import capo_compute_optimizer_automation.types.organizational_unit_ids


class ListOrganizationalUnitsRequest(TypedDict, closed=True):
    organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organizational_unit_ids.OrganizationalUnitIds"
    ]
    """<p> The organizational unit (OU) or organization root IDs to return. If you don't specify this parameter, the operation returns the organization root and every OU. </p>"""
    max_results: NotRequired["int"]
    """<p> The maximum number of organizational units to return in a single response. If you don't specify a value, the default is 1,000. </p>"""
    next_token: NotRequired[
        "capo_compute_optimizer_automation.types.next_token.NextToken"
    ]
    """<p> The token to use to retrieve the next page of results. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListOrganizationalUnitsRequest) -> dict:
    out: dict = {}
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organizational_unit_ids.serialize_aws_json_1_0(
                value["organizational_unit_ids"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListOrganizationalUnitsRequest:
    out: ListOrganizationalUnitsRequest = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organizational_unit_ids

        out["organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organizational_unit_ids.deserialize_aws_json_1_0(
                data["organizationalUnitIds"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListOrganizationalUnitsRequest) -> dict:
    out: dict = {}
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organizational_unit_ids.serialize_cbor(
                value["organizational_unit_ids"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListOrganizationalUnitsRequest:
    out: ListOrganizationalUnitsRequest = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organizational_unit_ids

        out["organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organizational_unit_ids.deserialize_cbor(
                data["organizationalUnitIds"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
