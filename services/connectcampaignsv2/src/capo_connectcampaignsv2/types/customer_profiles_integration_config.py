"""Generated from Smithy shape ``com.amazonaws.connectcampaignsv2#CustomerProfilesIntegrationConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_connectcampaignsv2.types.arn
    import capo_connectcampaignsv2.types.object_type_names_map


class CustomerProfilesIntegrationConfig(TypedDict, closed=True):
    domain_arn: "capo_connectcampaignsv2.types.arn.Arn"
    object_type_names: (
        "capo_connectcampaignsv2.types.object_type_names_map.ObjectTypeNamesMap"
    )


# --- restJson1 ser/de ---
def _serialize_json(value: CustomerProfilesIntegrationConfig) -> dict:
    out: dict = {}
    out["domainArn"] = value["domain_arn"]
    import capo_connectcampaignsv2.types.object_type_names_map

    out["objectTypeNames"] = (
        capo_connectcampaignsv2.types.object_type_names_map._serialize_json(
            value["object_type_names"]
        )
    )
    return out
