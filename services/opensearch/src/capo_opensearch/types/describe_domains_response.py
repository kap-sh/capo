"""Generated from Smithy shape ``com.amazonaws.opensearch#DescribeDomainsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.domain_status_list


class DescribeDomainsResponse(TypedDict, closed=True):
    domain_status_list: "capo_opensearch.types.domain_status_list.DomainStatusList"
    """<p>The status of the requested domains.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeDomainsResponse:
    out: DescribeDomainsResponse = {}  # type: ignore[typeddict-item]
    if data.get("DomainStatusList") is not None:
        import capo_opensearch.types.domain_status_list

        out["domain_status_list"] = (
            capo_opensearch.types.domain_status_list._deserialize_json(
                data["DomainStatusList"]
            )
        )
    else:
        out["domain_status_list"] = []
    return out
