"""Generated from Smithy shape ``com.amazonaws.appstream#UpdateStackResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appstream.types.stack


class UpdateStackResult(TypedDict, closed=True):
    stack: NotRequired["capo_appstream.types.stack.Stack"]
    """<p>Information about the stack.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateStackResult:
    out: UpdateStackResult = {}  # type: ignore[typeddict-item]
    if data.get("Stack") is not None:
        import capo_appstream.types.stack

        out["stack"] = capo_appstream.types.stack._deserialize_aws_json_1_1(
            data["Stack"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> UpdateStackResult:
    out: UpdateStackResult = {}  # type: ignore[typeddict-item]
    if data.get("Stack") is not None:
        import capo_appstream.types.stack

        out["stack"] = capo_appstream.types.stack._deserialize_cbor(data["Stack"])
    return out
