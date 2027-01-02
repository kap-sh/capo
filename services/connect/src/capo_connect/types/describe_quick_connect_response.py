"""Generated from Smithy shape ``com.amazonaws.connect#DescribeQuickConnectResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.quick_connect


class DescribeQuickConnectResponse(TypedDict, closed=True):
    quick_connect: NotRequired["capo_connect.types.quick_connect.QuickConnect"]
    """<p>Information about the quick connect.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DescribeQuickConnectResponse:
    out: DescribeQuickConnectResponse = {}  # type: ignore[typeddict-item]
    if data.get("QuickConnect") is not None:
        import capo_connect.types.quick_connect

        out["quick_connect"] = capo_connect.types.quick_connect._deserialize_json(
            data["QuickConnect"]
        )
    return out
