"""Generated from Smithy shape ``com.amazonaws.dataexchange#SendApiAsset``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_dataexchange._auth._signers
import capo_dataexchange._auth._sigv4
import capo_dataexchange._protocol.eventstream
import capo_dataexchange.errors.access_denied_exception
import capo_dataexchange.errors.internal_server_exception
import capo_dataexchange.errors.resource_not_found_exception
import capo_dataexchange.errors.throttling_exception
import capo_dataexchange.errors.validation_exception
import capo_dataexchange.types.map_of__string
import capo_dataexchange.types.send_api_asset_request
import capo_dataexchange.types.send_api_asset_response
from capo_dataexchange._protocol.errors import parse_error_metadata_json
from capo_dataexchange._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_dataexchange._rule_engine._endpoint_runtime import add_host_prefix
from capo_dataexchange._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_dataexchange.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_dataexchange.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_dataexchange.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_dataexchange.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_dataexchange.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_dataexchange.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_dataexchange.types.send_api_asset_response.SendApiAssetResponse:
    out: capo_dataexchange.types.send_api_asset_response.SendApiAssetResponse = {
        "body": response.read().decode()
    }  # type: ignore[typeddict-item]
    out["response_headers"] = {
        k[0:]: v for k, v in response.headers.items() if k.lower().startswith("")
    }
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_dataexchange.types.send_api_asset_response.SendApiAssetResponse:
    out: capo_dataexchange.types.send_api_asset_response.SendApiAssetResponse = {
        "body": (await response.aread()).decode()
    }  # type: ignore[typeddict-item]
    out["response_headers"] = {
        k[0:]: v for k, v in response.headers.items() if k.lower().startswith("")
    }
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_dataexchange._auth._signers.Signer | None:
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
            sigv4_config = capo_dataexchange._auth._sigv4.build_sigv4_auth_scheme(
                "dataexchange", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_dataexchange._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_dataexchange.types.send_api_asset_request.SendApiAssetRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = add_host_prefix(endpoint.url, "api-fulfill.")
    url = url.rstrip("/") + "/v1"
    params: list[tuple[str, str]] = []
    if "query_string_parameters" in input_:
        for k, v in input_["query_string_parameters"].items():
            if isinstance(v, list):
                for item in v:
                    params.append((k, item))
            else:
                params.append((k, v))
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "request_headers" in input_:
        for k, v in input_["request_headers"].items():
            headers["x-amzn-dataexchange-header-" + k] = v
    if "asset_id" in input_:
        headers["x-amzn-dataexchange-asset-id"] = input_["asset_id"]
    if "data_set_id" in input_:
        headers["x-amzn-dataexchange-data-set-id"] = input_["data_set_id"]
    if "method" in input_:
        headers["x-amzn-dataexchange-http-method"] = input_["method"]
    if "path" in input_:
        headers["x-amzn-dataexchange-path"] = input_["path"]
    if "revision_id" in input_:
        headers["x-amzn-dataexchange-revision-id"] = input_["revision_id"]
    if "body" in input_:
        body: bytes | None = input_["body"].encode()
        headers["content-type"] = "text/plain"
    else:
        body = b""
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def send_api_asset(
    options: OperationOptions,
    input_: capo_dataexchange.types.send_api_asset_request.SendApiAssetRequest,
) -> tuple[
    capo_dataexchange.types.send_api_asset_response.SendApiAssetResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_send_api_asset(
    options: AsyncOperationOptions,
    input_: capo_dataexchange.types.send_api_asset_request.SendApiAssetRequest,
) -> tuple[
    capo_dataexchange.types.send_api_asset_response.SendApiAssetResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
