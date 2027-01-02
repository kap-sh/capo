"""Generated from Smithy shape ``com.amazonaws.codecommit#CreateCommit``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codecommit._auth._signers
import capo_codecommit._auth._sigv4
import capo_codecommit._protocol.eventstream
import capo_codecommit.errors.branch_does_not_exist_exception
import capo_codecommit.errors.branch_name_is_tag_name_exception
import capo_codecommit.errors.branch_name_required_exception
import capo_codecommit.errors.commit_message_length_exceeded_exception
import capo_codecommit.errors.directory_name_conflicts_with_file_name_exception
import capo_codecommit.errors.encryption_integrity_checks_failed_exception
import capo_codecommit.errors.encryption_key_access_denied_exception
import capo_codecommit.errors.encryption_key_disabled_exception
import capo_codecommit.errors.encryption_key_not_found_exception
import capo_codecommit.errors.encryption_key_unavailable_exception
import capo_codecommit.errors.file_content_and_source_file_specified_exception
import capo_codecommit.errors.file_content_size_limit_exceeded_exception
import capo_codecommit.errors.file_does_not_exist_exception
import capo_codecommit.errors.file_entry_required_exception
import capo_codecommit.errors.file_mode_required_exception
import capo_codecommit.errors.file_name_conflicts_with_directory_name_exception
import capo_codecommit.errors.file_path_conflicts_with_submodule_path_exception
import capo_codecommit.errors.folder_content_size_limit_exceeded_exception
import capo_codecommit.errors.invalid_branch_name_exception
import capo_codecommit.errors.invalid_deletion_parameter_exception
import capo_codecommit.errors.invalid_email_exception
import capo_codecommit.errors.invalid_file_mode_exception
import capo_codecommit.errors.invalid_parent_commit_id_exception
import capo_codecommit.errors.invalid_path_exception
import capo_codecommit.errors.invalid_repository_name_exception
import capo_codecommit.errors.maximum_file_entries_exceeded_exception
import capo_codecommit.errors.name_length_exceeded_exception
import capo_codecommit.errors.no_change_exception
import capo_codecommit.errors.parent_commit_does_not_exist_exception
import capo_codecommit.errors.parent_commit_id_outdated_exception
import capo_codecommit.errors.parent_commit_id_required_exception
import capo_codecommit.errors.path_required_exception
import capo_codecommit.errors.put_file_entry_conflict_exception
import capo_codecommit.errors.repository_does_not_exist_exception
import capo_codecommit.errors.repository_name_required_exception
import capo_codecommit.errors.restricted_source_file_exception
import capo_codecommit.errors.same_path_request_exception
import capo_codecommit.errors.source_file_or_content_required_exception
import capo_codecommit.types.create_commit_input
import capo_codecommit.types.create_commit_output
import capo_codecommit.types.delete_file_entries
import capo_codecommit.types.files_metadata
import capo_codecommit.types.put_file_entries
import capo_codecommit.types.set_file_mode_entries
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
        case "BranchDoesNotExistException":
            raise capo_codecommit.errors.branch_does_not_exist_exception.BranchDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "BranchNameIsTagNameException":
            raise capo_codecommit.errors.branch_name_is_tag_name_exception.BranchNameIsTagNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "BranchNameRequiredException":
            raise capo_codecommit.errors.branch_name_required_exception.BranchNameRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "CommitMessageLengthExceededException":
            raise capo_codecommit.errors.commit_message_length_exceeded_exception.CommitMessageLengthExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "DirectoryNameConflictsWithFileNameException":
            raise capo_codecommit.errors.directory_name_conflicts_with_file_name_exception.DirectoryNameConflictsWithFileNameException._from_aws_json_1_1(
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
        case "FileContentAndSourceFileSpecifiedException":
            raise capo_codecommit.errors.file_content_and_source_file_specified_exception.FileContentAndSourceFileSpecifiedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FileContentSizeLimitExceededException":
            raise capo_codecommit.errors.file_content_size_limit_exceeded_exception.FileContentSizeLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FileDoesNotExistException":
            raise capo_codecommit.errors.file_does_not_exist_exception.FileDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FileEntryRequiredException":
            raise capo_codecommit.errors.file_entry_required_exception.FileEntryRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FileModeRequiredException":
            raise capo_codecommit.errors.file_mode_required_exception.FileModeRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FileNameConflictsWithDirectoryNameException":
            raise capo_codecommit.errors.file_name_conflicts_with_directory_name_exception.FileNameConflictsWithDirectoryNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FilePathConflictsWithSubmodulePathException":
            raise capo_codecommit.errors.file_path_conflicts_with_submodule_path_exception.FilePathConflictsWithSubmodulePathException._from_aws_json_1_1(
                data, message, response=response
            )
        case "FolderContentSizeLimitExceededException":
            raise capo_codecommit.errors.folder_content_size_limit_exceeded_exception.FolderContentSizeLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidBranchNameException":
            raise capo_codecommit.errors.invalid_branch_name_exception.InvalidBranchNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidDeletionParameterException":
            raise capo_codecommit.errors.invalid_deletion_parameter_exception.InvalidDeletionParameterException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidEmailException":
            raise capo_codecommit.errors.invalid_email_exception.InvalidEmailException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidFileModeException":
            raise capo_codecommit.errors.invalid_file_mode_exception.InvalidFileModeException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParentCommitIdException":
            raise capo_codecommit.errors.invalid_parent_commit_id_exception.InvalidParentCommitIdException._from_aws_json_1_1(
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
        case "MaximumFileEntriesExceededException":
            raise capo_codecommit.errors.maximum_file_entries_exceeded_exception.MaximumFileEntriesExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NameLengthExceededException":
            raise capo_codecommit.errors.name_length_exceeded_exception.NameLengthExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NoChangeException":
            raise capo_codecommit.errors.no_change_exception.NoChangeException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ParentCommitDoesNotExistException":
            raise capo_codecommit.errors.parent_commit_does_not_exist_exception.ParentCommitDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ParentCommitIdOutdatedException":
            raise capo_codecommit.errors.parent_commit_id_outdated_exception.ParentCommitIdOutdatedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ParentCommitIdRequiredException":
            raise capo_codecommit.errors.parent_commit_id_required_exception.ParentCommitIdRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "PathRequiredException":
            raise capo_codecommit.errors.path_required_exception.PathRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "PutFileEntryConflictException":
            raise capo_codecommit.errors.put_file_entry_conflict_exception.PutFileEntryConflictException._from_aws_json_1_1(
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
        case "RestrictedSourceFileException":
            raise capo_codecommit.errors.restricted_source_file_exception.RestrictedSourceFileException._from_aws_json_1_1(
                data, message, response=response
            )
        case "SamePathRequestException":
            raise capo_codecommit.errors.same_path_request_exception.SamePathRequestException._from_aws_json_1_1(
                data, message, response=response
            )
        case "SourceFileOrContentRequiredException":
            raise capo_codecommit.errors.source_file_or_content_required_exception.SourceFileOrContentRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.create_commit_output.CreateCommitOutput:
    out: capo_codecommit.types.create_commit_output.CreateCommitOutput = (
        capo_codecommit.types.create_commit_output._deserialize_aws_json_1_1(
            json.loads(response.read() or b"{}")
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_codecommit.types.create_commit_output.CreateCommitOutput:
    out: capo_codecommit.types.create_commit_output.CreateCommitOutput = (
        capo_codecommit.types.create_commit_output._deserialize_aws_json_1_1(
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
    input_: capo_codecommit.types.create_commit_input.CreateCommitInput,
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
    headers["X-Amz-Target"] = "CodeCommit_20150413.CreateCommit"
    body: bytes | None = json.dumps(
        capo_codecommit.types.create_commit_input._serialize_aws_json_1_1(input_),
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


def create_commit(
    options: OperationOptions,
    input_: capo_codecommit.types.create_commit_input.CreateCommitInput,
) -> tuple[
    capo_codecommit.types.create_commit_output.CreateCommitOutput, zapros.Response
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


async def async_create_commit(
    options: AsyncOperationOptions,
    input_: capo_codecommit.types.create_commit_input.CreateCommitInput,
) -> tuple[
    capo_codecommit.types.create_commit_output.CreateCommitOutput, zapros.Response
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
