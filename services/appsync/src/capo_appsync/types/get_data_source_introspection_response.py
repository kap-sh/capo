"""Generated from Smithy shape ``com.amazonaws.appsync#GetDataSourceIntrospectionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.data_source_introspection_result
    import capo_appsync.types.data_source_introspection_status
    import capo_appsync.types.string


class GetDataSourceIntrospectionResponse(TypedDict, closed=True):
    introspection_id: NotRequired["capo_appsync.types.string.String"]
    """<p>The introspection ID. Each introspection contains a unique ID that can be used to reference the instrospection record.</p>"""
    introspection_status: NotRequired[
        "capo_appsync.types.data_source_introspection_status.DataSourceIntrospectionStatus"
    ]
    """<p>The status of the introspection during retrieval. By default, when a new instrospection is being retrieved, the status will be set to <code>PROCESSING</code>. Once the operation has been completed, the status will change to <code>SUCCESS</code> or <code>FAILED</code> depending on how the data was parsed. A <code>FAILED</code> operation will return an error and its details as an <code>introspectionStatusDetail</code>.</p>"""
    introspection_status_detail: NotRequired["capo_appsync.types.string.String"]
    """<p>The error detail field. When a <code>FAILED</code> <code>introspectionStatus</code> is returned, the <code>introspectionStatusDetail</code> will also return the exact error that was generated during the operation.</p>"""
    introspection_result: NotRequired[
        "capo_appsync.types.data_source_introspection_result.DataSourceIntrospectionResult"
    ]
    """<p>The <code>DataSourceIntrospectionResult</code> object data.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetDataSourceIntrospectionResponse:
    out: GetDataSourceIntrospectionResponse = {}  # type: ignore[typeddict-item]
    if data.get("introspectionId") is not None:
        out["introspection_id"] = data["introspectionId"]
    if data.get("introspectionStatus") is not None:
        import capo_appsync.types.data_source_introspection_status

        out["introspection_status"] = (
            capo_appsync.types.data_source_introspection_status._deserialize_json(
                data["introspectionStatus"]
            )
        )
    if data.get("introspectionStatusDetail") is not None:
        out["introspection_status_detail"] = data["introspectionStatusDetail"]
    if data.get("introspectionResult") is not None:
        import capo_appsync.types.data_source_introspection_result

        out["introspection_result"] = (
            capo_appsync.types.data_source_introspection_result._deserialize_json(
                data["introspectionResult"]
            )
        )
    return out
