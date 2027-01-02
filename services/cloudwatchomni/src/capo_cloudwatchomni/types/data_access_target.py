"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#DataAccessTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.data_access_action_list


class DataAccessTarget(TypedDict, closed=True):
    actions: "capo_cloudwatchomni.types.data_access_action_list.DataAccessActionList"
    """The actions of one service, each with its service prefix, for example "logs:StartQuery"."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DataAccessTarget) -> dict:
    out: dict = {}
    import capo_cloudwatchomni.types.data_access_action_list

    out["actions"] = capo_cloudwatchomni.types.data_access_action_list._serialize_cbor(
        value["actions"]
    )
    return out
