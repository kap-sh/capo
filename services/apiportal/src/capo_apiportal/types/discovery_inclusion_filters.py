"""Generated from Smithy shape ``com.amazonaws.apiportal#DiscoveryInclusionFilters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apiportal.types.account_id_list
    import capo_apiportal.types.organizational_unit_id_list


class DiscoveryInclusionFilters(TypedDict, closed=True):
    organizational_unit_ids: NotRequired[
        "capo_apiportal.types.organizational_unit_id_list.OrganizationalUnitIdList"
    ]
    """List of organizational unit IDs to include in discovery."""
    account_ids: NotRequired["capo_apiportal.types.account_id_list.AccountIdList"]
    """List of AWS account IDs to include in discovery."""


# --- restJson1 ser/de ---
def _serialize_json(value: DiscoveryInclusionFilters) -> dict:
    out: dict = {}
    if "organizational_unit_ids" in value:
        import capo_apiportal.types.organizational_unit_id_list

        out["organizationalUnitIds"] = (
            capo_apiportal.types.organizational_unit_id_list._serialize_json(
                value["organizational_unit_ids"]
            )
        )
    if "account_ids" in value:
        import capo_apiportal.types.account_id_list

        out["accountIds"] = capo_apiportal.types.account_id_list._serialize_json(
            value["account_ids"]
        )
    return out


def _deserialize_json(data: dict) -> DiscoveryInclusionFilters:
    out: DiscoveryInclusionFilters = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnitIds") is not None:
        import capo_apiportal.types.organizational_unit_id_list

        out["organizational_unit_ids"] = (
            capo_apiportal.types.organizational_unit_id_list._deserialize_json(
                data["organizationalUnitIds"]
            )
        )
    if data.get("accountIds") is not None:
        import capo_apiportal.types.account_id_list

        out["account_ids"] = capo_apiportal.types.account_id_list._deserialize_json(
            data["accountIds"]
        )
    return out
