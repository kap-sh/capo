"""Generated from Smithy shape ``com.amazonaws.fsx#AggregateConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fsx.types.aggregates
    import capo_fsx.types.total_constituents


class AggregateConfiguration(TypedDict, closed=True):
    aggregates: NotRequired["capo_fsx.types.aggregates.Aggregates"]
    """<p>The list of aggregates that this volume resides on. Aggregates are storage pools which make up your primary storage tier. Each high-availability (HA) pair has one aggregate. The names of the aggregates map to the names of the aggregates in the ONTAP CLI and REST API. For FlexVols, there will always be a single entry.</p> <p>Amazon FSx responds with an HTTP status code 400 (Bad Request) for the following conditions:</p> <ul> <li> <p>The strings in the value of <code>Aggregates</code> are not are not formatted as <code>aggrX</code>, where X is a number between 1 and 12.</p> </li> <li> <p>The value of <code>Aggregates</code> contains aggregates that are not present.</p> </li> <li> <p>One or more of the aggregates supplied are too close to the volume limit to support adding more volumes.</p> </li> </ul>"""
    total_constituents: NotRequired[
        "capo_fsx.types.total_constituents.TotalConstituents"
    ]
    """<p>The total number of constituents this FlexGroup volume has. Not applicable for FlexVols.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AggregateConfiguration:
    out: AggregateConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("Aggregates") is not None:
        import capo_fsx.types.aggregates

        out["aggregates"] = capo_fsx.types.aggregates._deserialize_aws_json_1_1(
            data["Aggregates"]
        )
    if data.get("TotalConstituents") is not None:
        out["total_constituents"] = data["TotalConstituents"]
    return out
