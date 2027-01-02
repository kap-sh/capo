"""Generated from Smithy shape ``com.amazonaws.codecommit#UpdatePullRequestApprovalRuleContent``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codecommit._auth._signers
import capo_codecommit._auth._sigv4
import capo_codecommit._protocol.eventstream
import capo_codecommit.errors.approval_rule_content_required_exception
import capo_codecommit.errors.approval_rule_does_not_exist_exception
import capo_codecommit.errors.approval_rule_name_required_exception
import capo_codecommit.errors.cannot_modify_approval_rule_from_template_exception
import capo_codecommit.errors.encryption_integrity_checks_failed_exception
import capo_codecommit.errors.encryption_key_access_denied_exception
import capo_codecommit.errors.encryption_key_disabled_exception
import capo_codecommit.errors.encryption_key_not_found_exception
import capo_codecommit.errors.encryption_key_unavailable_exception
import capo_codecommit.errors.invalid_approval_rule_content_exception
import capo_codecommit.errors.invalid_approval_rule_name_exception
import capo_codecommit.errors.invalid_pull_request_id_exception
import capo_codecommit.errors.invalid_rule_content_sha256_exception
import capo_codecommit.errors.pull_request_already_closed_exception
import capo_codecommit.errors.pull_request_does_not_exist_exception
import capo_codecommit.errors.pull_request_id_required_exception
import capo_codecommit.types.approval_rule
import capo_codecommit.types.update_pull_request_approval_rule_content_input
import capo_codecommit.types.update_pull_request_approval_rule_content_output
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
        case "ApprovalRuleContentRequiredException":
            raise capo_codecommit.errors.approval_rule_content_required_exception.ApprovalRuleContentRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ApprovalRuleDoesNotExistException":
            raise capo_codecommit.errors.approval_rule_does_not_exist_exception.ApprovalRuleDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ApprovalRuleNameRequiredException":
            raise capo_codecommit.errors.approval_rule_name_required_exception.ApprovalRuleNameRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CannotModifyApprovalRuleFromTemplateException":
            raise capo_codecommit.errors.cannot_modify_approval_rule_from_template_exception.CannotModifyApprovalRuleFromTemplateException._from_aws_json_1_1(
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
        case "InvalidApprovalRuleContentException":
            raise capo_codecommit.errors.invalid_approval_rule_content_exception.InvalidApprovalRuleContentException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidApprovalRuleNameException":
            raise capo_codecommit.errors.invalid_approval_rule_name_exception.InvalidApprovalRuleNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidPullRequestIdException":
            raise capo_codecommit.errors.invalid_pull_request_id_exception.InvalidPullRequestIdException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidRuleContentSha256Exception":
            raise capo_codecommit.errors.invalid_rule_content_sha256_exception.InvalidRuleContentSha256Exception._from_aws_json_1_1(
                data, message, response=response
            )
        case "PullRequestAlreadyClosedException":
            raise capo_codecommit.errors.pull_request_already_closed_exception.PullRequestAlreadyClosedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "PullRequestDoesNotExistException":
            raise capo_codecommit.errors.pull_request_does_not_exist_exception.PullRequestDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "PullRequestIdRequiredException":
            raise capo_codecommit.errors.pull_request_id_required_exception.PullRequestIdRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.update_pull_request_approval_rule_content_output.UpdatePullRequestApprovalRuleContentOutput:
    out: capo_codecommit.types.update_pull_request_approval_rule_content_output.UpdatePullRequestApprovalRuleContentOutput = capo_codecommit.types.update_pull_request_approval_rule_content_output._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.update_pull_request_approval_rule_content_output.UpdatePullRequestApprovalRuleContentOutput:
    out: capo_codecommit.types.update_pull_request_approval_rule_content_output.UpdatePullRequestApprovalRuleContentOutput = capo_codecommit.types.update_pull_request_approval_rule_content_output._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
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
    input_: capo_codecommit.types.update_pull_request_approval_rule_content_input.UpdatePullRequestApprovalRuleContentInput,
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
    headers["X-Amz-Target"] = "CodeCommit_20150413.UpdatePullRequestApprovalRuleContent"
    body: bytes | None = json.dumps(
        capo_codecommit.types.update_pull_request_approval_rule_content_input._serialize_aws_json_1_1(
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


def update_pull_request_approval_rule_content(
    options: OperationOptions,
    input_: capo_codecommit.types.update_pull_request_approval_rule_content_input.UpdatePullRequestApprovalRuleContentInput,
) -> tuple[
    capo_codecommit.types.update_pull_request_approval_rule_content_output.UpdatePullRequestApprovalRuleContentOutput,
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


async def async_update_pull_request_approval_rule_content(
    options: AsyncOperationOptions,
    input_: capo_codecommit.types.update_pull_request_approval_rule_content_input.UpdatePullRequestApprovalRuleContentInput,
) -> tuple[
    capo_codecommit.types.update_pull_request_approval_rule_content_output.UpdatePullRequestApprovalRuleContentOutput,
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
