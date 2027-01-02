"""Generated from Smithy shape ``com.amazonaws.frauddetector#BatchGetVariableRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.name_list


class BatchGetVariableRequest(TypedDict, closed=True):
    names: "capo_frauddetector.types.name_list.NameList"
    """<p>The list of variable names to get.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetVariableRequest) -> dict:
    out: dict = {}
    import capo_frauddetector.types.name_list

    out["names"] = capo_frauddetector.types.name_list._serialize_aws_json_1_1(
        value["names"]
    )
    return out
