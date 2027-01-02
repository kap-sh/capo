"""Generated from Smithy shape ``com.amazonaws.ecrpublic#CompleteLayerUpload``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_ecr_public._auth._signers
import capo_ecr_public._auth._sigv4
import capo_ecr_public._protocol.eventstream
import capo_ecr_public.errors.empty_upload_exception
import capo_ecr_public.errors.invalid_layer_exception
import capo_ecr_public.errors.invalid_parameter_exception
import capo_ecr_public.errors.layer_already_exists_exception
import capo_ecr_public.errors.layer_part_too_small_exception
import capo_ecr_public.errors.registry_not_found_exception
import capo_ecr_public.errors.repository_not_found_exception
import capo_ecr_public.errors.server_exception
import capo_ecr_public.errors.unsupported_command_exception
import capo_ecr_public.errors.upload_not_found_exception
import capo_ecr_public.types.complete_layer_upload_request
import capo_ecr_public.types.complete_layer_upload_response
import capo_ecr_public.types.layer_digest_list
import capo_ecr_public.types.repository_type
from capo_ecr_public._protocol.errors import parse_error_metadata_json
from capo_ecr_public._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_ecr_public._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_ecr_public.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "EmptyUploadException":
            raise capo_ecr_public.errors.empty_upload_exception.EmptyUploadException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidLayerException":
            raise capo_ecr_public.errors.invalid_layer_exception.InvalidLayerException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterException":
            raise capo_ecr_public.errors.invalid_parameter_exception.InvalidParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LayerAlreadyExistsException":
            raise capo_ecr_public.errors.layer_already_exists_exception.LayerAlreadyExistsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "LayerPartTooSmallException":
            raise capo_ecr_public.errors.layer_part_too_small_exception.LayerPartTooSmallException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RegistryNotFoundException":
            raise capo_ecr_public.errors.registry_not_found_exception.RegistryNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryNotFoundException":
            raise capo_ecr_public.errors.repository_not_found_exception.RepositoryNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServerException":
            raise capo_ecr_public.errors.server_exception.ServerException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedCommandException":
            raise capo_ecr_public.errors.unsupported_command_exception.UnsupportedCommandException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UploadNotFoundException":
            raise capo_ecr_public.errors.upload_not_found_exception.UploadNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse:
    out: capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse = capo_ecr_public.types.complete_layer_upload_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse:
    out: capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse = capo_ecr_public.types.complete_layer_upload_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_ecr_public._auth._signers.Signer | None:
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
            sigv4_config = capo_ecr_public._auth._sigv4.build_sigv4_auth_scheme(
                "ecr-public", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_ecr_public._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_ecr_public.types.complete_layer_upload_request.CompleteLayerUploadRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["X-Amz-Target"] = "SpencerFrontendService.CompleteLayerUpload"
    body: bytes | None = json.dumps(
        capo_ecr_public.types.complete_layer_upload_request._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def complete_layer_upload(
    options: OperationOptions,
    input_: capo_ecr_public.types.complete_layer_upload_request.CompleteLayerUploadRequest,
) -> tuple[
    capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse,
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


async def async_complete_layer_upload(
    options: AsyncOperationOptions,
    input_: capo_ecr_public.types.complete_layer_upload_request.CompleteLayerUploadRequest,
) -> tuple[
    capo_ecr_public.types.complete_layer_upload_response.CompleteLayerUploadResponse,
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
