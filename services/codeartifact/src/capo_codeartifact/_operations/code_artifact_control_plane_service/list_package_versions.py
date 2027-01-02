"""Generated from Smithy shape ``com.amazonaws.codeartifact#ListPackageVersions``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codeartifact._auth._signers
import capo_codeartifact._auth._sigv4
import capo_codeartifact._protocol.eventstream
import capo_codeartifact.errors.access_denied_exception
import capo_codeartifact.errors.internal_server_exception
import capo_codeartifact.errors.resource_not_found_exception
import capo_codeartifact.errors.throttling_exception
import capo_codeartifact.errors.validation_exception
import capo_codeartifact.types.list_package_versions_request
import capo_codeartifact.types.list_package_versions_result
import capo_codeartifact.types.package_format
import capo_codeartifact.types.package_version_origin_type
import capo_codeartifact.types.package_version_sort_type
import capo_codeartifact.types.package_version_status
import capo_codeartifact.types.package_version_summary_list
from capo_codeartifact._protocol.errors import parse_error_metadata_json
from capo_codeartifact._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_codeartifact._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codeartifact.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_codeartifact.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_codeartifact.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_codeartifact.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_codeartifact.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_codeartifact.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codeartifact.types.list_package_versions_result.ListPackageVersionsResult:
    out: capo_codeartifact.types.list_package_versions_result.ListPackageVersionsResult = capo_codeartifact.types.list_package_versions_result._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codeartifact.types.list_package_versions_result.ListPackageVersionsResult:
    out: capo_codeartifact.types.list_package_versions_result.ListPackageVersionsResult = capo_codeartifact.types.list_package_versions_result._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codeartifact._auth._signers.Signer | None:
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
            sigv4_config = capo_codeartifact._auth._sigv4.build_sigv4_auth_scheme(
                "codeartifact", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_codeartifact._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codeartifact.types.list_package_versions_request.ListPackageVersionsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_codeartifact.types.package_format
    import capo_codeartifact.types.package_version_origin_type
    import capo_codeartifact.types.package_version_sort_type
    import capo_codeartifact.types.package_version_status

    url = endpoint.url.rstrip("/") + "/v1/package/versions"
    params: list[tuple[str, str]] = []
    if "domain" in input_:
        params.append(("domain", input_["domain"]))
    if "domain_owner" in input_:
        params.append(("domain-owner", input_["domain_owner"]))
    if "repository" in input_:
        params.append(("repository", input_["repository"]))
    if "format" in input_:
        params.append(
            (
                "format",
                capo_codeartifact.types.package_format._serialize_json(
                    input_["format"]
                ),
            )
        )
    if "namespace" in input_:
        params.append(("namespace", input_["namespace"]))
    if "package" in input_:
        params.append(("package", input_["package"]))
    if "status" in input_:
        params.append(
            (
                "status",
                capo_codeartifact.types.package_version_status._serialize_json(
                    input_["status"]
                ),
            )
        )
    if "sort_by" in input_:
        params.append(
            (
                "sortBy",
                capo_codeartifact.types.package_version_sort_type._serialize_json(
                    input_["sort_by"]
                ),
            )
        )
    if "max_results" in input_:
        params.append(("max-results", str(input_["max_results"])))
    if "next_token" in input_:
        params.append(("next-token", input_["next_token"]))
    if "origin_type" in input_:
        params.append(
            (
                "originType",
                capo_codeartifact.types.package_version_origin_type._serialize_json(
                    input_["origin_type"]
                ),
            )
        )
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = b""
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


def list_package_versions(
    options: OperationOptions,
    input_: capo_codeartifact.types.list_package_versions_request.ListPackageVersionsRequest,
) -> tuple[
    capo_codeartifact.types.list_package_versions_result.ListPackageVersionsResult,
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


async def async_list_package_versions(
    options: AsyncOperationOptions,
    input_: capo_codeartifact.types.list_package_versions_request.ListPackageVersionsRequest,
) -> tuple[
    capo_codeartifact.types.list_package_versions_result.ListPackageVersionsResult,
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
