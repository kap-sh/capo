"""Generated from Smithy shape ``com.amazonaws.context#DataSourceLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_context.types.arn_string


class DataSourceLocation(TypedDict, closed=True):
    arn: "capo_context.types.arn_string.ArnString"
    """<p>The ARN of the data source. Its account segment must be your account when you create the connection.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DataSourceLocation) -> dict:
    out: dict = {}
    out["arn"] = value["arn"]
    return out


def _deserialize_cbor(data: dict) -> DataSourceLocation:
    out: DataSourceLocation = {}  # type: ignore[typeddict-item]
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    return out
