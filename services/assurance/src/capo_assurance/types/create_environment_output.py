"""Generated from Smithy shape ``com.amazonaws.assurance#CreateEnvironmentOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.resource_arn


class CreateEnvironmentOutput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.resource_arn.ResourceArn"
    """<p>The ARN of the newly created governance environment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateEnvironmentOutput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    return out


def deserialize_cbor(data: dict) -> CreateEnvironmentOutput:
    out: CreateEnvironmentOutput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    return out
