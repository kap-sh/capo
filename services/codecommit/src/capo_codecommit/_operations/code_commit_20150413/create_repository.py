"""Generated from Smithy shape ``com.amazonaws.codecommit#CreateRepository``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codecommit._auth._signers
import capo_codecommit._auth._sigv4
import capo_codecommit._protocol.eventstream
import capo_codecommit.errors.encryption_integrity_checks_failed_exception
import capo_codecommit.errors.encryption_key_access_denied_exception
import capo_codecommit.errors.encryption_key_disabled_exception
import capo_codecommit.errors.encryption_key_invalid_id_exception
import capo_codecommit.errors.encryption_key_invalid_usage_exception
import capo_codecommit.errors.encryption_key_not_found_exception
import capo_codecommit.errors.encryption_key_unavailable_exception
import capo_codecommit.errors.invalid_repository_description_exception
import capo_codecommit.errors.invalid_repository_name_exception
import capo_codecommit.errors.invalid_system_tag_usage_exception
import capo_codecommit.errors.invalid_tags_map_exception
import capo_codecommit.errors.operation_not_allowed_exception
import capo_codecommit.errors.repository_limit_exceeded_exception
import capo_codecommit.errors.repository_name_exists_exception
import capo_codecommit.errors.repository_name_required_exception
import capo_codecommit.errors.tag_policy_exception
import capo_codecommit.errors.too_many_tags_exception
import capo_codecommit.types.create_repository_input
import capo_codecommit.types.create_repository_output
import capo_codecommit.types.repository_metadata
import capo_codecommit.types.tags_map
from capo_codecommit._protocol.errors import parse_error_metadata_json
from capo_codecommit._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_codecommit._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codecommit.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "EncryptionIntegrityChecksFailedException":
            raise capo_codecommit.errors.encryption_integrity_checks_failed_exception.EncryptionIntegrityChecksFailedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyAccessDeniedException":
            raise capo_codecommit.errors.encryption_key_access_denied_exception.EncryptionKeyAccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyDisabledException":
            raise capo_codecommit.errors.encryption_key_disabled_exception.EncryptionKeyDisabledException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyInvalidIdException":
            raise capo_codecommit.errors.encryption_key_invalid_id_exception.EncryptionKeyInvalidIdException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyInvalidUsageException":
            raise capo_codecommit.errors.encryption_key_invalid_usage_exception.EncryptionKeyInvalidUsageException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyNotFoundException":
            raise capo_codecommit.errors.encryption_key_not_found_exception.EncryptionKeyNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyUnavailableException":
            raise capo_codecommit.errors.encryption_key_unavailable_exception.EncryptionKeyUnavailableException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidRepositoryDescriptionException":
            raise capo_codecommit.errors.invalid_repository_description_exception.InvalidRepositoryDescriptionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidRepositoryNameException":
            raise capo_codecommit.errors.invalid_repository_name_exception.InvalidRepositoryNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidSystemTagUsageException":
            raise capo_codecommit.errors.invalid_system_tag_usage_exception.InvalidSystemTagUsageException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTagsMapException":
            raise capo_codecommit.errors.invalid_tags_map_exception.InvalidTagsMapException._from_aws_json_1_1(
                data, message, response=response
            )
        case "OperationNotAllowedException":
            raise capo_codecommit.errors.operation_not_allowed_exception.OperationNotAllowedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryLimitExceededException":
            raise capo_codecommit.errors.repository_limit_exceeded_exception.RepositoryLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryNameExistsException":
            raise capo_codecommit.errors.repository_name_exists_exception.RepositoryNameExistsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryNameRequiredException":
            raise capo_codecommit.errors.repository_name_required_exception.RepositoryNameRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TagPolicyException":
            raise capo_codecommit.errors.tag_policy_exception.TagPolicyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyTagsException":
            raise capo_codecommit.errors.too_many_tags_exception.TooManyTagsException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.create_repository_output.CreateRepositoryOutput:
    out: capo_codecommit.types.create_repository_output.CreateRepositoryOutput = (
        capo_codecommit.types.create_repository_output._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.create_repository_output.CreateRepositoryOutput:
    out: capo_codecommit.types.create_repository_output.CreateRepositoryOutput = (
        capo_codecommit.types.create_repository_output._deserialize_aws_json_1_1(
            json.loads(await response.aread() or b"{}")
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codecommit._auth._signers.Signer | None:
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
            sigv4_config = capo_codecommit._auth._sigv4.build_sigv4_auth_scheme(
                "codecommit", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_codecommit._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codecommit.types.create_repository_input.CreateRepositoryInput,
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
    headers["X-Amz-Target"] = "CodeCommit_20150413.CreateRepository"
    body: bytes | None = json.dumps(
        capo_codecommit.types.create_repository_input._serialize_aws_json_1_1(input_),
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


def create_repository(
    options: OperationOptions,
    input_: capo_codecommit.types.create_repository_input.CreateRepositoryInput,
) -> tuple[
    capo_codecommit.types.create_repository_output.CreateRepositoryOutput,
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


async def async_create_repository(
    options: AsyncOperationOptions,
    input_: capo_codecommit.types.create_repository_input.CreateRepositoryInput,
) -> tuple[
    capo_codecommit.types.create_repository_output.CreateRepositoryOutput,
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
