"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#UpdateListenerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.listener


class UpdateListenerResponse(TypedDict, closed=True):
    listener: NotRequired["capo_global_accelerator.types.listener.Listener"]
    """<p>Information for the updated listener.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateListenerResponse:
    out: UpdateListenerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Listener") is not None:
        import capo_global_accelerator.types.listener

        out["listener"] = (
            capo_global_accelerator.types.listener._deserialize_aws_json_1_1(
                data["Listener"]
            )
        )
    return out
