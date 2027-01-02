"""Generated from Smithy shape ``com.amazonaws.codecommit#DescribeMergeConflicts``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codecommit._auth._signers
import capo_codecommit._auth._sigv4
import capo_codecommit._protocol.eventstream
import capo_codecommit.errors.commit_does_not_exist_exception
import capo_codecommit.errors.commit_required_exception
import capo_codecommit.errors.encryption_integrity_checks_failed_exception
import capo_codecommit.errors.encryption_key_access_denied_exception
import capo_codecommit.errors.encryption_key_disabled_exception
import capo_codecommit.errors.encryption_key_not_found_exception
import capo_codecommit.errors.encryption_key_unavailable_exception
import capo_codecommit.errors.file_does_not_exist_exception
import capo_codecommit.errors.invalid_commit_exception
import capo_codecommit.errors.invalid_conflict_detail_level_exception
import capo_codecommit.errors.invalid_conflict_resolution_strategy_exception
import capo_codecommit.errors.invalid_continuation_token_exception
import capo_codecommit.errors.invalid_max_merge_hunks_exception
import capo_codecommit.errors.invalid_merge_option_exception
import capo_codecommit.errors.invalid_path_exception
import capo_codecommit.errors.invalid_repository_name_exception
import capo_codecommit.errors.maximum_file_content_to_load_exceeded_exception
import capo_codecommit.errors.maximum_items_to_compare_exceeded_exception
import capo_codecommit.errors.merge_option_required_exception
import capo_codecommit.errors.path_required_exception
import capo_codecommit.errors.repository_does_not_exist_exception
import capo_codecommit.errors.repository_name_required_exception
import capo_codecommit.errors.tips_divergence_exceeded_exception
import capo_codecommit.types.conflict_detail_level_type_enum
import capo_codecommit.types.conflict_metadata
import capo_codecommit.types.conflict_resolution_strategy_type_enum
import capo_codecommit.types.describe_merge_conflicts_input
import capo_codecommit.types.describe_merge_conflicts_output
import capo_codecommit.types.merge_hunks
import capo_codecommit.types.merge_option_type_enum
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
        case "CommitDoesNotExistException":
            raise capo_codecommit.errors.commit_does_not_exist_exception.CommitDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CommitRequiredException":
            raise capo_codecommit.errors.commit_required_exception.CommitRequiredException._from_aws_json_1_1(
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
        case "FileDoesNotExistException":
            raise capo_codecommit.errors.file_does_not_exist_exception.FileDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidCommitException":
            raise capo_codecommit.errors.invalid_commit_exception.InvalidCommitException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidConflictDetailLevelException":
            raise capo_codecommit.errors.invalid_conflict_detail_level_exception.InvalidConflictDetailLevelException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidConflictResolutionStrategyException":
            raise capo_codecommit.errors.invalid_conflict_resolution_strategy_exception.InvalidConflictResolutionStrategyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidContinuationTokenException":
            raise capo_codecommit.errors.invalid_continuation_token_exception.InvalidContinuationTokenException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidMaxMergeHunksException":
            raise capo_codecommit.errors.invalid_max_merge_hunks_exception.InvalidMaxMergeHunksException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidMergeOptionException":
            raise capo_codecommit.errors.invalid_merge_option_exception.InvalidMergeOptionException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidPathException":
            raise capo_codecommit.errors.invalid_path_exception.InvalidPathException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidRepositoryNameException":
            raise capo_codecommit.errors.invalid_repository_name_exception.InvalidRepositoryNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MaximumFileContentToLoadExceededException":
            raise capo_codecommit.errors.maximum_file_content_to_load_exceeded_exception.MaximumFileContentToLoadExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MaximumItemsToCompareExceededException":
            raise capo_codecommit.errors.maximum_items_to_compare_exceeded_exception.MaximumItemsToCompareExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "MergeOptionRequiredException":
            raise capo_codecommit.errors.merge_option_required_exception.MergeOptionRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "PathRequiredException":
            raise capo_codecommit.errors.path_required_exception.PathRequiredException._from_aws_json_1_1(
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
        case "TipsDivergenceExceededException":
            raise capo_codecommit.errors.tips_divergence_exceeded_exception.TipsDivergenceExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.describe_merge_conflicts_output.DescribeMergeConflictsOutput:
    out: capo_codecommit.types.describe_merge_conflicts_output.DescribeMergeConflictsOutput = capo_codecommit.types.describe_merge_conflicts_output._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.describe_merge_conflicts_output.DescribeMergeConflictsOutput:
    out: capo_codecommit.types.describe_merge_conflicts_output.DescribeMergeConflictsOutput = capo_codecommit.types.describe_merge_conflicts_output._deserialize_aws_json_1_1(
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
    input_: capo_codecommit.types.describe_merge_conflicts_input.DescribeMergeConflictsInput,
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
    headers["X-Amz-Target"] = "CodeCommit_20150413.DescribeMergeConflicts"
    body: bytes | None = json.dumps(
        capo_codecommit.types.describe_merge_conflicts_input._serialize_aws_json_1_1(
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


def describe_merge_conflicts(
    options: OperationOptions,
    input_: capo_codecommit.types.describe_merge_conflicts_input.DescribeMergeConflictsInput,
) -> tuple[
    capo_codecommit.types.describe_merge_conflicts_output.DescribeMergeConflictsOutput,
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


async def async_describe_merge_conflicts(
    options: AsyncOperationOptions,
    input_: capo_codecommit.types.describe_merge_conflicts_input.DescribeMergeConflictsInput,
) -> tuple[
    capo_codecommit.types.describe_merge_conflicts_output.DescribeMergeConflictsOutput,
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
