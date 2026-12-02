"""Generated from Smithy shape ``com.amazonaws.assurance#ListControlResourcesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.discovered_resource_list
    import capo_assurance.types.pagination_token


class ListControlResourcesOutput(TypedDict, closed=True):
    resources: "capo_assurance.types.discovered_resource_list.DiscoveredResourceList"
    """<p>The discovered resources that are in scope for the control.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token for the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListControlResourcesOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.discovered_resource_list

    out["resources"] = capo_assurance.types.discovered_resource_list.serialize_cbor(
        value["resources"]
    )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListControlResourcesOutput:
    out: ListControlResourcesOutput = {}  # type: ignore[typeddict-item]
    if data.get("resources") is not None:
        import capo_assurance.types.discovered_resource_list

        out["resources"] = (
            capo_assurance.types.discovered_resource_list.deserialize_cbor(
                data["resources"]
            )
        )
    else:
        out["resources"] = []
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
