"""Generated from Smithy shape ``com.amazonaws.context#IngestionConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.role_arn


class IngestionConfig(TypedDict, closed=True):
    role_arn: "capo_context.types.role_arn.RoleArn"
    """<p>The IAM role in your account that a data producer assumes to push data into this connection's agent contexts. Your account must own the role.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: IngestionConfig) -> dict:
    out: dict = {}
    out["roleArn"] = value["role_arn"]
    return out


def _deserialize_cbor(data: dict) -> IngestionConfig:
    out: IngestionConfig = {}  # type: ignore[typeddict-item]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    else:
        out["role_arn"] = ""
    return out
