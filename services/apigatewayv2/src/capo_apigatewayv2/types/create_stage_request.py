"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#CreateStageRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__boolean
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.access_log_settings
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.route_settings
    import capo_apigatewayv2.types.route_settings_map
    import capo_apigatewayv2.types.stage_variables_map
    import capo_apigatewayv2.types.string_with_length_between0_and1024
    import capo_apigatewayv2.types.string_with_length_between1_and128
    import capo_apigatewayv2.types.tags


class CreateStageRequest(TypedDict, closed=True):
    access_log_settings: NotRequired[
        "capo_apigatewayv2.types.access_log_settings.AccessLogSettings"
    ]
    """<p>Settings for logging access in this stage.</p>"""
    api_id: "capo_apigatewayv2.types.__string.__string"
    """<p>The API identifier.</p>"""
    auto_deploy: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether updates to an API automatically trigger a new deployment. The default value is false.</p>"""
    client_certificate_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The identifier of a client certificate for a Stage. Supported only for WebSocket APIs.</p>"""
    default_route_settings: NotRequired[
        "capo_apigatewayv2.types.route_settings.RouteSettings"
    ]
    """<p>The default route settings for the stage.</p>"""
    deployment_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The deployment identifier of the API stage.</p>"""
    description: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between0_and1024.StringWithLengthBetween0And1024"
    ]
    """<p>The description for the API stage.</p>"""
    route_settings: NotRequired[
        "capo_apigatewayv2.types.route_settings_map.RouteSettingsMap"
    ]
    """<p>Route settings for the stage, by routeKey.</p>"""
    stage_name: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between1_and128.StringWithLengthBetween1And128"
    ]
    """<p>The name of the stage.</p>"""
    stage_variables: NotRequired[
        "capo_apigatewayv2.types.stage_variables_map.StageVariablesMap"
    ]
    """<p>A map that defines the stage variables for a Stage. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-._~:/?#&amp;=,]+.</p>"""
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateStageRequest) -> dict:
    out: dict = {}
    if "access_log_settings" in value:
        import capo_apigatewayv2.types.access_log_settings

        out["accessLogSettings"] = (
            capo_apigatewayv2.types.access_log_settings._serialize_json(
                value["access_log_settings"]
            )
        )
    if "auto_deploy" in value:
        out["autoDeploy"] = value["auto_deploy"]
    if "client_certificate_id" in value:
        out["clientCertificateId"] = value["client_certificate_id"]
    if "default_route_settings" in value:
        import capo_apigatewayv2.types.route_settings

        out["defaultRouteSettings"] = (
            capo_apigatewayv2.types.route_settings._serialize_json(
                value["default_route_settings"]
            )
        )
    if "deployment_id" in value:
        out["deploymentId"] = value["deployment_id"]
    if "description" in value:
        out["description"] = value["description"]
    if "route_settings" in value:
        import capo_apigatewayv2.types.route_settings_map

        out["routeSettings"] = (
            capo_apigatewayv2.types.route_settings_map._serialize_json(
                value["route_settings"]
            )
        )
    if "stage_name" in value:
        out["stageName"] = value["stage_name"]
    if "stage_variables" in value:
        import capo_apigatewayv2.types.stage_variables_map

        out["stageVariables"] = (
            capo_apigatewayv2.types.stage_variables_map._serialize_json(
                value["stage_variables"]
            )
        )
    if "tags" in value:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._serialize_json(value["tags"])
    return out
