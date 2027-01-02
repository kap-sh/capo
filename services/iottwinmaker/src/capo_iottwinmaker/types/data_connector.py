"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#DataConnector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iottwinmaker.types.boolean
    import capo_iottwinmaker.types.lambda_function

DataConnector = TypedDict(
    "DataConnector",
    {
        "lambda": NotRequired["capo_iottwinmaker.types.lambda_function.LambdaFunction"],
        "is_native": NotRequired["capo_iottwinmaker.types.boolean.Boolean"],
    },
    closed=True,
)


# --- restJson1 ser/de ---
def _serialize_json(value: DataConnector) -> dict:
    out: dict = {}
    if "lambda" in value:
        import capo_iottwinmaker.types.lambda_function

        out["lambda"] = capo_iottwinmaker.types.lambda_function._serialize_json(
            value["lambda"]
        )
    if "is_native" in value:
        out["isNative"] = value["is_native"]
    return out


def _deserialize_json(data: dict) -> DataConnector:
    out: DataConnector = {}  # type: ignore[typeddict-item]
    if data.get("lambda") is not None:
        import capo_iottwinmaker.types.lambda_function

        out["lambda"] = capo_iottwinmaker.types.lambda_function._deserialize_json(
            data["lambda"]
        )
    if data.get("isNative") is not None:
        out["is_native"] = data["isNative"]
    return out
