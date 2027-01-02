"""Generated from Smithy shape ``com.amazonaws.health#DescribeEntityAggregatesForOrganizationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.organization_entity_aggregates_list


class DescribeEntityAggregatesForOrganizationResponse(TypedDict, closed=True):
    organization_entity_aggregates: NotRequired[
        "capo_health.types.organization_entity_aggregates_list.OrganizationEntityAggregatesList"
    ]
    """<p>The list of entity aggregates for each of the specified accounts that are affected by each of the specified events.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(
    data: dict,
) -> DescribeEntityAggregatesForOrganizationResponse:
    out: DescribeEntityAggregatesForOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("organizationEntityAggregates") is not None:
        import capo_health.types.organization_entity_aggregates_list

        out["organization_entity_aggregates"] = (
            capo_health.types.organization_entity_aggregates_list._deserialize_aws_json_1_1(
                data["organizationEntityAggregates"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeEntityAggregatesForOrganizationResponse:
    out: DescribeEntityAggregatesForOrganizationResponse = {}  # type: ignore[typeddict-item]
    if data.get("organizationEntityAggregates") is not None:
        import capo_health.types.organization_entity_aggregates_list

        out["organization_entity_aggregates"] = (
            capo_health.types.organization_entity_aggregates_list._deserialize_cbor(
                data["organizationEntityAggregates"]
            )
        )
    return out
