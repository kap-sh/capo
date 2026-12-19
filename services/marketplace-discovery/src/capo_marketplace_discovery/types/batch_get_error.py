"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#BatchGetError``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.batch_get_error_code


class BatchGetError(TypedDict, closed=True):
    identifier: "str"
    """<p>The ID from the request entry that failed.</p>"""
    code: "capo_marketplace_discovery.types.batch_get_error_code.BatchGetErrorCode"
    """<p>The category of the failure.</p>"""
    message: "str"
    """<p>A human-readable description of the failure.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BatchGetError) -> dict:
    out: dict = {}
    out["identifier"] = value["identifier"]
    import capo_marketplace_discovery.types.batch_get_error_code

    out["code"] = capo_marketplace_discovery.types.batch_get_error_code.serialize_json(
        value["code"]
    )
    out["message"] = value["message"]
    return out


def deserialize_json(data: dict) -> BatchGetError:
    out: BatchGetError = {}  # type: ignore[typeddict-item]
    if data.get("identifier") is not None:
        out["identifier"] = data["identifier"]
    else:
        out["identifier"] = ""
    if data.get("code") is not None:
        import capo_marketplace_discovery.types.batch_get_error_code

        out["code"] = (
            capo_marketplace_discovery.types.batch_get_error_code.deserialize_json(
                data["code"]
            )
        )
    else:
        import typing

        out["code"] = typing.cast(
            "capo_marketplace_discovery.types.batch_get_error_code.BatchGetErrorCode",
            "",
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    else:
        out["message"] = ""
    return out
