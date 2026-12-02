"""Generated from Smithy shape ``com.amazonaws.assurance#ListDiscoveredResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.coverage_status
    import capo_assurance.types.discovered_resource_list
    import capo_assurance.types.pagination_token


class ListDiscoveredResourcesOutput(TypedDict, closed=True):
    resource_identifiers: (
        "capo_assurance.types.discovered_resource_list.DiscoveredResourceList"
    )
    """<p>The resources for this page of results.</p>"""
    coverage: NotRequired["capo_assurance.types.coverage_status.CoverageStatus"]
    """<p>Specifies whether the environment's resource inventory has finished loading. When the value is absent, treat it as <code>COMPLETE</code>. Valid values:</p> <ul> <li> <p> <code>COMPLETE</code> – The inventory has finished loading.</p> </li> <li> <p> <code>PARTIAL</code> – The inventory is still loading after the environment was created, so the list can be missing resources that a later call returns.</p> </li> </ul>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListDiscoveredResourcesOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.discovered_resource_list

    out["resourceIdentifiers"] = (
        capo_assurance.types.discovered_resource_list.serialize_cbor(
            value["resource_identifiers"]
        )
    )
    if "coverage" in value:
        import capo_assurance.types.coverage_status

        out["coverage"] = capo_assurance.types.coverage_status.serialize_cbor(
            value["coverage"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListDiscoveredResourcesOutput:
    out: ListDiscoveredResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("resourceIdentifiers") is not None:
        import capo_assurance.types.discovered_resource_list

        out["resource_identifiers"] = (
            capo_assurance.types.discovered_resource_list.deserialize_cbor(
                data["resourceIdentifiers"]
            )
        )
    else:
        out["resource_identifiers"] = []
    if data.get("coverage") is not None:
        import capo_assurance.types.coverage_status

        out["coverage"] = capo_assurance.types.coverage_status.deserialize_cbor(
            data["coverage"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
