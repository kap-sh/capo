"""Generated from Smithy shape ``com.amazonaws.appconfig#CreateHostedConfigurationVersion``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_appconfig._auth._signers
import capo_appconfig._auth._sigv4
import capo_appconfig._protocol.eventstream
import capo_appconfig.errors.bad_request_exception
import capo_appconfig.errors.conflict_exception
import capo_appconfig.errors.internal_server_exception
import capo_appconfig.errors.payload_too_large_exception
import capo_appconfig.errors.resource_not_found_exception
import capo_appconfig.errors.service_quota_exceeded_exception
import capo_appconfig.types.blob
import capo_appconfig.types.create_hosted_configuration_version_request
import capo_appconfig.types.hosted_configuration_version
from capo_appconfig._protocol.errors import parse_error_metadata_json
from capo_appconfig._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_appconfig._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_appconfig.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_appconfig.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_appconfig.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_appconfig.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "PayloadTooLargeException":
            raise capo_appconfig.errors.payload_too_large_exception.PayloadTooLargeException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_appconfig.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_appconfig.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_appconfig.types.hosted_configuration_version.HostedConfigurationVersion:
    payload = b"".join(response.iter_raw())
    out: capo_appconfig.types.hosted_configuration_version.HostedConfigurationVersion = {}  # type: ignore[typeddict-item]
    if payload:
        out["content"] = payload
    if "Application-Id" in response.headers:
        out["application_id"] = response.headers["Application-Id"]
    if "Configuration-Profile-Id" in response.headers:
        out["configuration_profile_id"] = response.headers["Configuration-Profile-Id"]
    if "Version-Number" in response.headers:
        out["version_number"] = int(response.headers["Version-Number"])
    else:
        out["version_number"] = 0
    if "Description" in response.headers:
        out["description"] = response.headers["Description"]
    if "Content-Type" in response.headers:
        out["content_type"] = response.headers["Content-Type"]
    if "VersionLabel" in response.headers:
        out["version_label"] = response.headers["VersionLabel"]
    if "KmsKeyArn" in response.headers:
        out["kms_key_arn"] = response.headers["KmsKeyArn"]
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_appconfig.types.hosted_configuration_version.HostedConfigurationVersion:
    payload = b"".join([chunk async for chunk in response.async_iter_raw()])
    out: capo_appconfig.types.hosted_configuration_version.HostedConfigurationVersion = {}  # type: ignore[typeddict-item]
    if payload:
        out["content"] = payload
    if "Application-Id" in response.headers:
        out["application_id"] = response.headers["Application-Id"]
    if "Configuration-Profile-Id" in response.headers:
        out["configuration_profile_id"] = response.headers["Configuration-Profile-Id"]
    if "Version-Number" in response.headers:
        out["version_number"] = int(response.headers["Version-Number"])
    else:
        out["version_number"] = 0
    if "Description" in response.headers:
        out["description"] = response.headers["Description"]
    if "Content-Type" in response.headers:
        out["content_type"] = response.headers["Content-Type"]
    if "VersionLabel" in response.headers:
        out["version_label"] = response.headers["VersionLabel"]
    if "KmsKeyArn" in response.headers:
        out["kms_key_arn"] = response.headers["KmsKeyArn"]
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_appconfig._auth._signers.Signer | None:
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
            sigv4_config = capo_appconfig._auth._sigv4.build_sigv4_auth_scheme(
                "appconfig", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_appconfig._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_appconfig.types.create_hosted_configuration_version_request.CreateHostedConfigurationVersionRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/applications/{ApplicationId}/configurationprofiles/{ConfigurationProfileId}/hostedconfigurationversions"
    )
    url = url.replace("{ApplicationId}", quote(input_["application_id"], safe=""))
    url = url.replace(
        "{ConfigurationProfileId}", quote(input_["configuration_profile_id"], safe="")
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "description" in input_:
        headers["Description"] = input_["description"]
    if "content_type" in input_:
        headers["Content-Type"] = input_["content_type"]
    if "latest_version_number" in input_:
        headers["Latest-Version-Number"] = str(input_["latest_version_number"])
    if "version_label" in input_:
        headers["VersionLabel"] = input_["version_label"]
    body: bytes | None = input_["content"]
    headers["content-type"] = "application/octet-stream"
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


def create_hosted_configuration_version(
    options: OperationOptions,
    input_: capo_appconfig.types.create_hosted_configuration_version_request.CreateHostedConfigurationVersionRequest,
) -> tuple[
    capo_appconfig.types.hosted_configuration_version.HostedConfigurationVersion,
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


async def async_create_hosted_configuration_version(
    options: AsyncOperationOptions,
    input_: capo_appconfig.types.create_hosted_configuration_version_request.CreateHostedConfigurationVersionRequest,
) -> tuple[
    capo_appconfig.types.hosted_configuration_version.HostedConfigurationVersion,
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
