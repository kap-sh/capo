"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#UpdateStageResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__boolean
    import capo_apigatewayv2.types.__string
    import capo_apigatewayv2.types.__timestamp_iso8601
    import capo_apigatewayv2.types.access_log_settings
    import capo_apigatewayv2.types.id
    import capo_apigatewayv2.types.route_settings
    import capo_apigatewayv2.types.route_settings_map
    import capo_apigatewayv2.types.stage_variables_map
    import capo_apigatewayv2.types.string_with_length_between0_and1024
    import capo_apigatewayv2.types.string_with_length_between1_and128
    import capo_apigatewayv2.types.tags


class UpdateStageResponse(TypedDict, closed=True):
    access_log_settings: NotRequired[
        "capo_apigatewayv2.types.access_log_settings.AccessLogSettings"
    ]
    """<p>Settings for logging access in this stage.</p>"""
    api_gateway_managed: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether a stage is managed by API Gateway. If you created an API using quick create, the $default stage is managed by API Gateway. You can't modify the $default stage.</p>"""
    auto_deploy: NotRequired["capo_apigatewayv2.types.__boolean.__boolean"]
    """<p>Specifies whether updates to an API automatically trigger a new deployment. The default value is false.</p>"""
    client_certificate_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The identifier of a client certificate for a Stage. Supported only for WebSocket APIs.</p>"""
    created_date: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the stage was created.</p>"""
    default_route_settings: NotRequired[
        "capo_apigatewayv2.types.route_settings.RouteSettings"
    ]
    """<p>Default route settings for the stage.</p>"""
    deployment_id: NotRequired["capo_apigatewayv2.types.id.Id"]
    """<p>The identifier of the Deployment that the Stage is associated with. Can't be updated if autoDeploy is enabled.</p>"""
    description: NotRequired[
        "capo_apigatewayv2.types.string_with_length_between0_and1024.StringWithLengthBetween0And1024"
    ]
    """<p>The description of the stage.</p>"""
    last_deployment_status_message: NotRequired[
        "capo_apigatewayv2.types.__string.__string"
    ]
    """<p>Describes the status of the last deployment of a stage. Supported only for stages with autoDeploy enabled.</p>"""
    last_updated_date: NotRequired[
        "capo_apigatewayv2.types.__timestamp_iso8601.__timestampIso8601"
    ]
    """<p>The timestamp when the stage was last updated.</p>"""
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
    """<p>A map that defines the stage variables for a stage resource. Variable names can have alphanumeric and underscore characters, and the values must match [A-Za-z0-9-._~:/?#&amp;=,]+.</p>"""
    tags: NotRequired["capo_apigatewayv2.types.tags.Tags"]
    """<p>The collection of tags. Each tag element is associated with a given resource.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateStageResponse:
    out: UpdateStageResponse = {}  # type: ignore[typeddict-item]
    if data.get("accessLogSettings") is not None:
        import capo_apigatewayv2.types.access_log_settings

        out["access_log_settings"] = (
            capo_apigatewayv2.types.access_log_settings._deserialize_json(
                data["accessLogSettings"]
            )
        )
    if data.get("apiGatewayManaged") is not None:
        out["api_gateway_managed"] = data["apiGatewayManaged"]
    if data.get("autoDeploy") is not None:
        out["auto_deploy"] = data["autoDeploy"]
    if data.get("clientCertificateId") is not None:
        out["client_certificate_id"] = data["clientCertificateId"]
    if data.get("createdDate") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["created_date"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["createdDate"]
            )
        )
    if data.get("defaultRouteSettings") is not None:
        import capo_apigatewayv2.types.route_settings

        out["default_route_settings"] = (
            capo_apigatewayv2.types.route_settings._deserialize_json(
                data["defaultRouteSettings"]
            )
        )
    if data.get("deploymentId") is not None:
        out["deployment_id"] = data["deploymentId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("lastDeploymentStatusMessage") is not None:
        out["last_deployment_status_message"] = data["lastDeploymentStatusMessage"]
    if data.get("lastUpdatedDate") is not None:
        import capo_apigatewayv2.types.__timestamp_iso8601

        out["last_updated_date"] = (
            capo_apigatewayv2.types.__timestamp_iso8601._deserialize_json(
                data["lastUpdatedDate"]
            )
        )
    if data.get("routeSettings") is not None:
        import capo_apigatewayv2.types.route_settings_map

        out["route_settings"] = (
            capo_apigatewayv2.types.route_settings_map._deserialize_json(
                data["routeSettings"]
            )
        )
    if data.get("stageName") is not None:
        out["stage_name"] = data["stageName"]
    if data.get("stageVariables") is not None:
        import capo_apigatewayv2.types.stage_variables_map

        out["stage_variables"] = (
            capo_apigatewayv2.types.stage_variables_map._deserialize_json(
                data["stageVariables"]
            )
        )
    if data.get("tags") is not None:
        import capo_apigatewayv2.types.tags

        out["tags"] = capo_apigatewayv2.types.tags._deserialize_json(data["tags"])
    return out
