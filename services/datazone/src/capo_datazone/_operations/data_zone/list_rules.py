"""Generated from Smithy shape ``com.amazonaws.datazone#ListRules``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_datazone._auth._signers
import capo_datazone._auth._sigv4
import capo_datazone._protocol.eventstream
import capo_datazone.errors.access_denied_exception
import capo_datazone.errors.internal_server_exception
import capo_datazone.errors.resource_not_found_exception
import capo_datazone.errors.throttling_exception
import capo_datazone.errors.unauthorized_exception
import capo_datazone.errors.validation_exception
import capo_datazone.types.asset_type_identifiers
import capo_datazone.types.list_rules_input
import capo_datazone.types.list_rules_output
import capo_datazone.types.project_ids
import capo_datazone.types.rule_action
import capo_datazone.types.rule_summaries
import capo_datazone.types.rule_target_type
import capo_datazone.types.rule_type
from capo_datazone._protocol.errors import parse_error_metadata_json
from capo_datazone._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_datazone._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_datazone.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_datazone.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_datazone.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "UnauthorizedException":
            raise capo_datazone.errors.unauthorized_exception.UnauthorizedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_datazone.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_datazone.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_datazone.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_datazone.types.list_rules_output.ListRulesOutput:
    out: capo_datazone.types.list_rules_output.ListRulesOutput = (
        capo_datazone.types.list_rules_output._deserialize_json(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_datazone.types.list_rules_output.ListRulesOutput:
    out: capo_datazone.types.list_rules_output.ListRulesOutput = (
        capo_datazone.types.list_rules_output._deserialize_json(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_datazone._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_datazone._auth._sigv4.build_sigv4_auth_scheme(
                "datazone", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_datazone._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_datazone.types.list_rules_input.ListRulesInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region, UseFIPS=options.use_fips, Endpoint=options.endpoint
        )
    )  # noqa: F841
    import capo_datazone.types.rule_action
    import capo_datazone.types.rule_target_type
    import capo_datazone.types.rule_type

    url = (
        endpoint.url.rstrip("/")
        + "/v2/domains/{domainIdentifier}/list-rules/{targetType}/{targetIdentifier}"
    )
    url = url.replace("{domainIdentifier}", quote(input_["domain_identifier"], safe=""))
    url = url.replace(
        "{targetType}",
        quote(
            capo_datazone.types.rule_target_type._serialize_json(input_["target_type"]),
            safe="",
        ),
    )
    url = url.replace("{targetIdentifier}", quote(input_["target_identifier"], safe=""))
    params: list[tuple[str, str]] = []
    if "rule_type" in input_:
        params.append(
            (
                "ruleType",
                capo_datazone.types.rule_type._serialize_json(input_["rule_type"]),
            )
        )
    if "action" in input_:
        params.append(
            (
                "ruleAction",
                capo_datazone.types.rule_action._serialize_json(input_["action"]),
            )
        )
    if "project_ids" in input_:
        for item in input_["project_ids"]:
            params.append(("projectIds", item))
    if "asset_types" in input_:
        for item in input_["asset_types"]:
            params.append(("assetTypes", item))
    if "data_product" in input_:
        params.append(("dataProduct", "true" if input_["data_product"] else "false"))
    if "include_cascaded" in input_:
        params.append(
            ("includeCascaded", "true" if input_["include_cascaded"] else "false")
        )
    if "max_results" in input_:
        params.append(("maxResults", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("nextToken", input_["next_token"]))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = None
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "GET", headers=headers, body=body, context={"signer": signer}
    )


def list_rules(
    options: OperationOptions,
    input_: capo_datazone.types.list_rules_input.ListRulesInput,
) -> tuple[capo_datazone.types.list_rules_output.ListRulesOutput, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_list_rules(
    options: AsyncOperationOptions,
    input_: capo_datazone.types.list_rules_input.ListRulesInput,
) -> tuple[capo_datazone.types.list_rules_output.ListRulesOutput, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
