"""Generated from Smithy shape ``com.amazonaws.appsync#LambdaConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.invoke_type


class LambdaConfig(TypedDict, closed=True):
    invoke_type: NotRequired["capo_appsync.types.invoke_type.InvokeType"]
    """<p>The invocation type for a Lambda data source.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LambdaConfig) -> dict:
    out: dict = {}
    if "invoke_type" in value:
        import capo_appsync.types.invoke_type

        out["invokeType"] = capo_appsync.types.invoke_type._serialize_json(
            value["invoke_type"]
        )
    return out


def _deserialize_json(data: dict) -> LambdaConfig:
    out: LambdaConfig = {}  # type: ignore[typeddict-item]
    if data.get("invokeType") is not None:
        import capo_appsync.types.invoke_type

        out["invoke_type"] = capo_appsync.types.invoke_type._deserialize_json(
            data["invokeType"]
        )
    return out
