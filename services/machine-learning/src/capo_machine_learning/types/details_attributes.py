"""Generated from Smithy shape ``com.amazonaws.machinelearning#DetailsAttributes``."""

from typing import Literal, TypeAlias, cast

"""<p>Contains the key values of <code>DetailsMap</code>:</p> <ul> <li> <p> <code>PredictiveModelType</code> - Indicates the type of the <code>MLModel</code>.</p> </li> <li> <p> <code>Algorithm</code> - Indicates the algorithm that was used for the <code>MLModel</code>.</p> </li> </ul>"""
DetailsAttributes: TypeAlias = Literal[
    "PredictiveModelType",
    "Algorithm",
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: str) -> DetailsAttributes:
    return cast(DetailsAttributes, data)
