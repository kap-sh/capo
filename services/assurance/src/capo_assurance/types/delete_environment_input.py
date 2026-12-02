"""Generated from Smithy shape ``com.amazonaws.assurance#DeleteEnvironmentInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn


class DeleteEnvironmentInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: DeleteEnvironmentInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    return out


def deserialize_cbor(data: dict) -> DeleteEnvironmentInput:
    out: DeleteEnvironmentInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    return out
