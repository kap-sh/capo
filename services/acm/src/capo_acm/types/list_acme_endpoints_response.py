"""Generated from Smithy shape ``com.amazonaws.acm#ListAcmeEndpointsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.acme_endpoint_list


class ListAcmeEndpointsResponse(TypedDict, closed=True):
    acme_endpoints: NotRequired["capo_acm.types.acme_endpoint_list.AcmeEndpointList"]
    """<p>The list of ACME endpoints.</p>"""
    next_token: NotRequired["str"]
    """<p>A token for pagination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAcmeEndpointsResponse:
    out: ListAcmeEndpointsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AcmeEndpoints") is not None:
        import capo_acm.types.acme_endpoint_list

        out["acme_endpoints"] = (
            capo_acm.types.acme_endpoint_list._deserialize_aws_json_1_1(
                data["AcmeEndpoints"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out
