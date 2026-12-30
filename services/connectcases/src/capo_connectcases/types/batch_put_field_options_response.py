"""Generated from Smithy shape ``com.amazonaws.connectcases#BatchPutFieldOptionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connectcases.types.field_option_error_list


class BatchPutFieldOptionsResponse(TypedDict, closed=True):
    errors: NotRequired[
        "capo_connectcases.types.field_option_error_list.FieldOptionErrorList"
    ]
    """<p>A list of field errors. </p>"""


# --- restJson1 ser/de ---
def deserialize_json(data: dict) -> BatchPutFieldOptionsResponse:
    out: BatchPutFieldOptionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("errors") is not None:
        import capo_connectcases.types.field_option_error_list

        out["errors"] = (
            capo_connectcases.types.field_option_error_list.deserialize_json(
                data["errors"]
            )
        )
    return out
