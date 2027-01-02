"""Generated from Smithy shape ``com.amazonaws.managedblockchain#GetAccessorOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_managedblockchain.types.accessor


class GetAccessorOutput(TypedDict, closed=True):
    accessor: NotRequired["capo_managedblockchain.types.accessor.Accessor"]
    """<p>The properties of the accessor.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAccessorOutput:
    out: GetAccessorOutput = {}  # type: ignore[typeddict-item]
    if data.get("Accessor") is not None:
        import capo_managedblockchain.types.accessor

        out["accessor"] = capo_managedblockchain.types.accessor._deserialize_json(
            data["Accessor"]
        )
    return out
