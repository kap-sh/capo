"""Generated from Smithy shape ``com.amazonaws.support#DescribeCommunicationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_support.types.communication_list
    import capo_support.types.next_token


class DescribeCommunicationsResponse(TypedDict, closed=True):
    communications: NotRequired[
        "capo_support.types.communication_list.CommunicationList"
    ]
    """<p>The communications for the case.</p>"""
    next_token: NotRequired["capo_support.types.next_token.NextToken"]
    """<p>A resumption point for pagination.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeCommunicationsResponse:
    out: DescribeCommunicationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("communications") is not None:
        import capo_support.types.communication_list

        out["communications"] = (
            capo_support.types.communication_list._deserialize_aws_json_1_1(
                data["communications"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out
