"""Generated from Smithy shape ``com.amazonaws.context#DataSourceScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_context.types.resource_selector_list


class DataSourceScope(TypedDict, closed=True):
    selectors: NotRequired[
        "capo_context.types.resource_selector_list.ResourceSelectorList"
    ]
    """<p>The selectors describing which parts of the data source are in scope.</p>"""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DataSourceScope) -> dict:
    out: dict = {}
    if "selectors" in value:
        import capo_context.types.resource_selector_list

        out["selectors"] = capo_context.types.resource_selector_list._serialize_cbor(
            value["selectors"]
        )
    return out


def _deserialize_cbor(data: dict) -> DataSourceScope:
    out: DataSourceScope = {}  # type: ignore[typeddict-item]
    if data.get("selectors") is not None:
        import capo_context.types.resource_selector_list

        out["selectors"] = capo_context.types.resource_selector_list._deserialize_cbor(
            data["selectors"]
        )
    return out
