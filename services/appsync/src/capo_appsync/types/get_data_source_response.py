"""Generated from Smithy shape ``com.amazonaws.appsync#GetDataSourceResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.data_source


class GetDataSourceResponse(TypedDict, closed=True):
    data_source: NotRequired["capo_appsync.types.data_source.DataSource"]
    """<p>The <code>DataSource</code> object.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataSourceResponse:
    out: GetDataSourceResponse = {}  # type: ignore[typeddict-item]
    if data.get("dataSource") is not None:
        import capo_appsync.types.data_source

        out["data_source"] = capo_appsync.types.data_source._deserialize_json(
            data["dataSource"]
        )
    return out
