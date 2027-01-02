"""Generated from Smithy shape ``com.amazonaws.assurance#BatchGetControlInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_key_list
    import capo_assurance.types.environment_arn


class BatchGetControlInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    keys: "capo_assurance.types.control_key_list.ControlKeyList"
    """<p>The controls to retrieve, 1 to 100 per request. Keys must be unique within a request.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetControlInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    import capo_assurance.types.control_key_list

    out["keys"] = capo_assurance.types.control_key_list._serialize_cbor(value["keys"])
    return out
