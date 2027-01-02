"""Generated from Smithy shape ``com.amazonaws.codecommit#CreatePullRequest``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codecommit._auth._signers
import capo_codecommit._auth._sigv4
import capo_codecommit._protocol.eventstream
import capo_codecommit.errors.client_request_token_required_exception
import capo_codecommit.errors.encryption_integrity_checks_failed_exception
import capo_codecommit.errors.encryption_key_access_denied_exception
import capo_codecommit.errors.encryption_key_disabled_exception
import capo_codecommit.errors.encryption_key_not_found_exception
import capo_codecommit.errors.encryption_key_unavailable_exception
import capo_codecommit.errors.idempotency_parameter_mismatch_exception
import capo_codecommit.errors.invalid_client_request_token_exception
import capo_codecommit.errors.invalid_description_exception
import capo_codecommit.errors.invalid_reference_name_exception
import capo_codecommit.errors.invalid_repository_name_exception
import capo_codecommit.errors.invalid_target_exception
import capo_codecommit.errors.invalid_targets_exception
import capo_codecommit.errors.invalid_title_exception
import capo_codecommit.errors.maximum_open_pull_requests_exceeded_exception
import capo_codecommit.errors.multiple_repositories_in_pull_request_exception
import capo_codecommit.errors.reference_does_not_exist_exception
import capo_codecommit.errors.reference_name_required_exception
import capo_codecommit.errors.reference_type_not_supported_exception
import capo_codecommit.errors.repository_does_not_exist_exception
import capo_codecommit.errors.repository_name_required_exception
import capo_codecommit.errors.source_and_destination_are_same_exception
import capo_codecommit.errors.target_required_exception
import capo_codecommit.errors.targets_required_exception
import capo_codecommit.errors.title_required_exception
import capo_codecommit.types.create_pull_request_input
import capo_codecommit.types.create_pull_request_output
import capo_codecommit.types.pull_request
import capo_codecommit.types.target_list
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
        case "ClientRequestTokenRequiredException":
            raise capo_codecommit.errors.client_request_token_required_exception.ClientRequestTokenRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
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
        case "EncryptionKeyNotFoundException":
            raise capo_codecommit.errors.encryption_key_not_found_exception.EncryptionKeyNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EncryptionKeyUnavailableException":
            raise capo_codecommit.errors.encryption_key_unavailable_exception.EncryptionKeyUnavailableException._from_aws_json_1_1(
                data, message, response=response
            )
        case "IdempotencyParameterMismatchException":
            raise capo_codecommit.errors.idempotency_parameter_mismatch_exception.IdempotencyParameterMismatchException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidClientRequestTokenException":
            raise capo_codecommit.errors.invalid_client_request_token_exception.InvalidClientRequestTokenException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidDescriptionException":
            raise capo_codecommit.errors.invalid_description_exception.InvalidDescriptionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidReferenceNameException":
            raise capo_codecommit.errors.invalid_reference_name_exception.InvalidReferenceNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidRepositoryNameException":
            raise capo_codecommit.errors.invalid_repository_name_exception.InvalidRepositoryNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTargetException":
            raise capo_codecommit.errors.invalid_target_exception.InvalidTargetException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTargetsException":
            raise capo_codecommit.errors.invalid_targets_exception.InvalidTargetsException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTitleException":
            raise capo_codecommit.errors.invalid_title_exception.InvalidTitleException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MaximumOpenPullRequestsExceededException":
            raise capo_codecommit.errors.maximum_open_pull_requests_exceeded_exception.MaximumOpenPullRequestsExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MultipleRepositoriesInPullRequestException":
            raise capo_codecommit.errors.multiple_repositories_in_pull_request_exception.MultipleRepositoriesInPullRequestException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ReferenceDoesNotExistException":
            raise capo_codecommit.errors.reference_does_not_exist_exception.ReferenceDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ReferenceNameRequiredException":
            raise capo_codecommit.errors.reference_name_required_exception.ReferenceNameRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ReferenceTypeNotSupportedException":
            raise capo_codecommit.errors.reference_type_not_supported_exception.ReferenceTypeNotSupportedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryDoesNotExistException":
            raise capo_codecommit.errors.repository_does_not_exist_exception.RepositoryDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryNameRequiredException":
            raise capo_codecommit.errors.repository_name_required_exception.RepositoryNameRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "SourceAndDestinationAreSameException":
            raise capo_codecommit.errors.source_and_destination_are_same_exception.SourceAndDestinationAreSameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TargetRequiredException":
            raise capo_codecommit.errors.target_required_exception.TargetRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TargetsRequiredException":
            raise capo_codecommit.errors.targets_required_exception.TargetsRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TitleRequiredException":
            raise capo_codecommit.errors.title_required_exception.TitleRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.create_pull_request_output.CreatePullRequestOutput:
    out: capo_codecommit.types.create_pull_request_output.CreatePullRequestOutput = (
        capo_codecommit.types.create_pull_request_output._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.create_pull_request_output.CreatePullRequestOutput:
    out: capo_codecommit.types.create_pull_request_output.CreatePullRequestOutput = (
        capo_codecommit.types.create_pull_request_output._deserialize_aws_json_1_1(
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
    input_: capo_codecommit.types.create_pull_request_input.CreatePullRequestInput,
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
    headers["X-Amz-Target"] = "CodeCommit_20150413.CreatePullRequest"
    body: bytes | None = json.dumps(
        capo_codecommit.types.create_pull_request_input._serialize_aws_json_1_1(input_),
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


def create_pull_request(
    options: OperationOptions,
    input_: capo_codecommit.types.create_pull_request_input.CreatePullRequestInput,
) -> tuple[
    capo_codecommit.types.create_pull_request_output.CreatePullRequestOutput,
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


async def async_create_pull_request(
    options: AsyncOperationOptions,
    input_: capo_codecommit.types.create_pull_request_input.CreatePullRequestInput,
) -> tuple[
    capo_codecommit.types.create_pull_request_output.CreatePullRequestOutput,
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
