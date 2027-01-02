"""Generated from Smithy shape ``com.amazonaws.mq#SharedResourceError``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mq.types.__string
    import capo_mq.types.shared_resource_error_code


class SharedResourceError(TypedDict, closed=True):
    code: NotRequired[
        "capo_mq.types.shared_resource_error_code.SharedResourceErrorCode"
    ]
    """<p>The error code associated with the error.</p>"""
    message: NotRequired["capo_mq.types.__string.__string"]
    """<p>The error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SharedResourceError:
    out: SharedResourceError = {}  # type: ignore[typeddict-item]
    if data.get("code") is not None:
        import capo_mq.types.shared_resource_error_code

        out["code"] = capo_mq.types.shared_resource_error_code._deserialize_json(
            data["code"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out
