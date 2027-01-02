"""Generated from Smithy shape ``com.amazonaws.glue#SourceConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.connector_property_list
    import capo_glue.types.filter_configuration
    import capo_glue.types.http_method
    import capo_glue.types.pagination_configuration
    import capo_glue.types.path_string
    import capo_glue.types.response_configuration


class SourceConfiguration(TypedDict, closed=True):
    request_method: NotRequired["capo_glue.types.http_method.HTTPMethod"]
    """<p>The HTTP method to use for requests to this endpoint, such as GET, POST.</p>"""
    request_path: NotRequired["capo_glue.types.path_string.PathString"]
    """<p>The URL path for the REST endpoint, which may include parameter placeholders that will be replaced with actual values during requests.</p>"""
    request_parameters: NotRequired[
        "capo_glue.types.connector_property_list.ConnectorPropertyList"
    ]
    """<p>Configuration for request parameters that should be included in API calls, such as query parameters, headers, or body content.</p>"""
    response_configuration: NotRequired[
        "capo_glue.types.response_configuration.ResponseConfiguration"
    ]
    """<p>Configuration that defines how to parse and extract data from API responses, including success and error handling.</p>"""
    pagination_configuration: NotRequired[
        "capo_glue.types.pagination_configuration.PaginationConfiguration"
    ]
    """<p>Configuration for handling paginated responses from the REST API, supporting both cursor-based and offset-based pagination strategies.</p>"""
    filter_configuration: NotRequired[
        "capo_glue.types.filter_configuration.FilterConfiguration"
    ]
    """<p>Configuration for applying filter pushdown to REST API requests, defining how filter predicates are translated into query parameters or filter strings.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SourceConfiguration) -> dict:
    out: dict = {}
    if "request_method" in value:
        import capo_glue.types.http_method

        out["RequestMethod"] = capo_glue.types.http_method._serialize_aws_json_1_1(
            value["request_method"]
        )
    if "request_path" in value:
        out["RequestPath"] = value["request_path"]
    if "request_parameters" in value:
        import capo_glue.types.connector_property_list

        out["RequestParameters"] = (
            capo_glue.types.connector_property_list._serialize_aws_json_1_1(
                value["request_parameters"]
            )
        )
    if "response_configuration" in value:
        import capo_glue.types.response_configuration

        out["ResponseConfiguration"] = (
            capo_glue.types.response_configuration._serialize_aws_json_1_1(
                value["response_configuration"]
            )
        )
    if "pagination_configuration" in value:
        import capo_glue.types.pagination_configuration

        out["PaginationConfiguration"] = (
            capo_glue.types.pagination_configuration._serialize_aws_json_1_1(
                value["pagination_configuration"]
            )
        )
    if "filter_configuration" in value:
        import capo_glue.types.filter_configuration

        out["FilterConfiguration"] = (
            capo_glue.types.filter_configuration._serialize_aws_json_1_1(
                value["filter_configuration"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> SourceConfiguration:
    out: SourceConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("RequestMethod") is not None:
        import capo_glue.types.http_method

        out["request_method"] = capo_glue.types.http_method._deserialize_aws_json_1_1(
            data["RequestMethod"]
        )
    if data.get("RequestPath") is not None:
        out["request_path"] = data["RequestPath"]
    if data.get("RequestParameters") is not None:
        import capo_glue.types.connector_property_list

        out["request_parameters"] = (
            capo_glue.types.connector_property_list._deserialize_aws_json_1_1(
                data["RequestParameters"]
            )
        )
    if data.get("ResponseConfiguration") is not None:
        import capo_glue.types.response_configuration

        out["response_configuration"] = (
            capo_glue.types.response_configuration._deserialize_aws_json_1_1(
                data["ResponseConfiguration"]
            )
        )
    if data.get("PaginationConfiguration") is not None:
        import capo_glue.types.pagination_configuration

        out["pagination_configuration"] = (
            capo_glue.types.pagination_configuration._deserialize_aws_json_1_1(
                data["PaginationConfiguration"]
            )
        )
    if data.get("FilterConfiguration") is not None:
        import capo_glue.types.filter_configuration

        out["filter_configuration"] = (
            capo_glue.types.filter_configuration._deserialize_aws_json_1_1(
                data["FilterConfiguration"]
            )
        )
    return out
