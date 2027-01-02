"""Generated from Smithy shape ``com.amazonaws.globalaccelerator#DescribeListenerResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_global_accelerator.types.listener


class DescribeListenerResponse(TypedDict, closed=True):
    listener: NotRequired["capo_global_accelerator.types.listener.Listener"]
    """<p>The description of a listener.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeListenerResponse:
    out: DescribeListenerResponse = {}  # type: ignore[typeddict-item]
    if data.get("Listener") is not None:
        import capo_global_accelerator.types.listener

        out["listener"] = (
            capo_global_accelerator.types.listener._deserialize_aws_json_1_1(
                data["Listener"]
            )
        )
    return out
