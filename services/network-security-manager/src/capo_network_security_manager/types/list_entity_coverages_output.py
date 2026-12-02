"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#ListEntityCoveragesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_network_security_manager.types.next_token
    import capo_network_security_manager.types.resource_coverage_summary_list


class ListEntityCoveragesOutput(TypedDict, closed=True):
    next_token: NotRequired["capo_network_security_manager.types.next_token.NextToken"]
    """<p>The token for the next page of results. To retrieve the next page, call the operation again and provide this value. When there are no more results, this value is null.</p>"""
    resource_coverages: "capo_network_security_manager.types.resource_coverage_summary_list.ResourceCoverageSummaryList"
    """<p>The list of resource coverages for the Network Security Manager entity.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListEntityCoveragesOutput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    import capo_network_security_manager.types.resource_coverage_summary_list

    out["resourceCoverages"] = (
        capo_network_security_manager.types.resource_coverage_summary_list.serialize_json(
            value["resource_coverages"]
        )
    )
    return out


def deserialize_json(data: dict) -> ListEntityCoveragesOutput:
    out: ListEntityCoveragesOutput = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("resourceCoverages") is not None:
        import capo_network_security_manager.types.resource_coverage_summary_list

        out["resource_coverages"] = (
            capo_network_security_manager.types.resource_coverage_summary_list.deserialize_json(
                data["resourceCoverages"]
            )
        )
    else:
        out["resource_coverages"] = []
    return out
