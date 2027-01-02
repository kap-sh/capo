"""Generated from Smithy shape ``com.amazonaws.appsync#FunctionConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appsync.types.app_sync_runtime
    import capo_appsync.types.code
    import capo_appsync.types.mapping_template
    import capo_appsync.types.max_batch_size
    import capo_appsync.types.resource_name
    import capo_appsync.types.string
    import capo_appsync.types.sync_config


class FunctionConfiguration(TypedDict, closed=True):
    function_id: NotRequired["capo_appsync.types.string.String"]
    """<p>A unique ID representing the <code>Function</code> object.</p>"""
    function_arn: NotRequired["capo_appsync.types.string.String"]
    """<p>The Amazon Resource Name (ARN) of the <code>Function</code> object.</p>"""
    name: NotRequired["capo_appsync.types.resource_name.ResourceName"]
    """<p>The name of the <code>Function</code> object.</p>"""
    description: NotRequired["capo_appsync.types.string.String"]
    """<p>The <code>Function</code> description.</p>"""
    data_source_name: NotRequired["capo_appsync.types.resource_name.ResourceName"]
    """<p>The name of the <code>DataSource</code>.</p>"""
    request_mapping_template: NotRequired[
        "capo_appsync.types.mapping_template.MappingTemplate"
    ]
    """<p>The <code>Function</code> request mapping template. Functions support only the 2018-05-29 version of the request mapping template.</p>"""
    response_mapping_template: NotRequired[
        "capo_appsync.types.mapping_template.MappingTemplate"
    ]
    """<p>The <code>Function</code> response mapping template.</p>"""
    function_version: NotRequired["capo_appsync.types.string.String"]
    """<p>The version of the request mapping template. Currently, only the 2018-05-29 version of the template is supported.</p>"""
    sync_config: NotRequired["capo_appsync.types.sync_config.SyncConfig"]
    max_batch_size: "capo_appsync.types.max_batch_size.MaxBatchSize"
    """<p>The maximum batching size for a resolver.</p>"""
    runtime: NotRequired["capo_appsync.types.app_sync_runtime.AppSyncRuntime"]
    code: NotRequired["capo_appsync.types.code.Code"]
    """<p>The <code>function</code> code that contains the request and response functions. When code is used, the <code>runtime</code> is required. The <code>runtime</code> value must be <code>APPSYNC_JS</code>.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FunctionConfiguration:
    out: FunctionConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("functionId") is not None:
        out["function_id"] = data["functionId"]
    if data.get("functionArn") is not None:
        out["function_arn"] = data["functionArn"]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("dataSourceName") is not None:
        out["data_source_name"] = data["dataSourceName"]
    if data.get("requestMappingTemplate") is not None:
        out["request_mapping_template"] = data["requestMappingTemplate"]
    if data.get("responseMappingTemplate") is not None:
        out["response_mapping_template"] = data["responseMappingTemplate"]
    if data.get("functionVersion") is not None:
        out["function_version"] = data["functionVersion"]
    if data.get("syncConfig") is not None:
        import capo_appsync.types.sync_config

        out["sync_config"] = capo_appsync.types.sync_config._deserialize_json(
            data["syncConfig"]
        )
    if data.get("maxBatchSize") is not None:
        out["max_batch_size"] = data["maxBatchSize"]
    else:
        out["max_batch_size"] = 0
    if data.get("runtime") is not None:
        import capo_appsync.types.app_sync_runtime

        out["runtime"] = capo_appsync.types.app_sync_runtime._deserialize_json(
            data["runtime"]
        )
    if data.get("code") is not None:
        out["code"] = data["code"]
    return out
