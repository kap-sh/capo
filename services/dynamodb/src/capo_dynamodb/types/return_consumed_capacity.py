"""Generated from Smithy shape ``com.amazonaws.dynamodb#ReturnConsumedCapacity``."""

from typing import Literal, TypeAlias

"""<p>Determines the level of detail about either provisioned or on-demand throughput consumption that is returned in the response:</p> <ul> <li> <p> <code>INDEXES</code> - The response includes the aggregate <code>ConsumedCapacity</code> for the operation, together with <code>ConsumedCapacity</code> for each table and secondary index that was accessed.</p> <p>Note that some operations, such as <code>GetItem</code> and <code>BatchGetItem</code>, do not access any indexes at all. In these cases, specifying <code>INDEXES</code> will only return <code>ConsumedCapacity</code> information for table(s).</p> </li> <li> <p> <code>TOTAL</code> - The response includes only the aggregate <code>ConsumedCapacity</code> for the operation.</p> </li> <li> <p> <code>NONE</code> - No <code>ConsumedCapacity</code> details are included in the response.</p> </li> </ul>"""
ReturnConsumedCapacity: TypeAlias = Literal[
    "INDEXES",
    "TOTAL",
    "NONE",
]


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: ReturnConsumedCapacity) -> str:
    return value
