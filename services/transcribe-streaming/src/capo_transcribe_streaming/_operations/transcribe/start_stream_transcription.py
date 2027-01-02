"""Generated from Smithy shape ``com.amazonaws.transcribestreaming#StartStreamTranscription``."""

from __future__ import annotations

import functools
import json
from typing import Any, cast

import zapros
from typing_extensions import Never

import capo_transcribe_streaming._auth._signers
import capo_transcribe_streaming._auth._sigv4
import capo_transcribe_streaming._iter
import capo_transcribe_streaming._protocol.eventstream
import capo_transcribe_streaming.errors.bad_request_exception
import capo_transcribe_streaming.errors.conflict_exception
import capo_transcribe_streaming.errors.internal_failure_exception
import capo_transcribe_streaming.errors.limit_exceeded_exception
import capo_transcribe_streaming.errors.service_unavailable_exception
import capo_transcribe_streaming.types.audio_stream
import capo_transcribe_streaming.types.content_identification_type
import capo_transcribe_streaming.types.content_redaction_type
import capo_transcribe_streaming.types.language_code
import capo_transcribe_streaming.types.media_encoding
import capo_transcribe_streaming.types.partial_results_stability
import capo_transcribe_streaming.types.start_stream_transcription_request
import capo_transcribe_streaming.types.start_stream_transcription_response
import capo_transcribe_streaming.types.transcript_format
import capo_transcribe_streaming.types.transcript_result_stream
import capo_transcribe_streaming.types.vocabulary_filter_method
from capo_transcribe_streaming._protocol.errors import parse_error_metadata_json
from capo_transcribe_streaming._protocol.eventstream import (
    MessageDecoder,
    async_raw_stream_to_events,
    raw_stream_to_events,
)
from capo_transcribe_streaming._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_transcribe_streaming._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_transcribe_streaming.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "BadRequestException":
            raise capo_transcribe_streaming.errors.bad_request_exception.BadRequestException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_transcribe_streaming.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalFailureException":
            raise capo_transcribe_streaming.errors.internal_failure_exception.InternalFailureException._from_json(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_transcribe_streaming.errors.limit_exceeded_exception.LimitExceededException._from_json(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_transcribe_streaming.errors.service_unavailable_exception.ServiceUnavailableException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_transcribe_streaming.types.start_stream_transcription_response.StartStreamTranscriptionResponse:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_transcribe_streaming.types.transcript_result_stream._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.iter_bytes())
    out: capo_transcribe_streaming.types.start_stream_transcription_response.StartStreamTranscriptionResponse = {
        "transcript_result_stream": cast(
            Any, raw_stream_to_events(_iter, _message_decoder, _union_deser)
        )
    }  # type: ignore[reportAssignmentType]
    if "x-amzn-request-id" in response.headers:
        out["request_id"] = response.headers["x-amzn-request-id"]
    if "x-amzn-transcribe-language-code" in response.headers:
        out["language_code"] = (
            capo_transcribe_streaming.types.language_code._deserialize_json(
                response.headers["x-amzn-transcribe-language-code"]
            )
        )
    if "x-amzn-transcribe-sample-rate" in response.headers:
        out["media_sample_rate_hertz"] = int(
            response.headers["x-amzn-transcribe-sample-rate"]
        )
    if "x-amzn-transcribe-media-encoding" in response.headers:
        out["media_encoding"] = (
            capo_transcribe_streaming.types.media_encoding._deserialize_json(
                response.headers["x-amzn-transcribe-media-encoding"]
            )
        )
    if "x-amzn-transcribe-vocabulary-name" in response.headers:
        out["vocabulary_name"] = response.headers["x-amzn-transcribe-vocabulary-name"]
    if "x-amzn-transcribe-session-id" in response.headers:
        out["session_id"] = response.headers["x-amzn-transcribe-session-id"]
    if "x-amzn-transcribe-vocabulary-filter-name" in response.headers:
        out["vocabulary_filter_name"] = response.headers[
            "x-amzn-transcribe-vocabulary-filter-name"
        ]
    if "x-amzn-transcribe-vocabulary-filter-method" in response.headers:
        out["vocabulary_filter_method"] = (
            capo_transcribe_streaming.types.vocabulary_filter_method._deserialize_json(
                response.headers["x-amzn-transcribe-vocabulary-filter-method"]
            )
        )
    if "x-amzn-transcribe-show-speaker-label" in response.headers:
        out["show_speaker_label"] = (
            response.headers["x-amzn-transcribe-show-speaker-label"].lower() == "true"
        )
    else:
        out["show_speaker_label"] = False
    if "x-amzn-transcribe-enable-channel-identification" in response.headers:
        out["enable_channel_identification"] = (
            response.headers["x-amzn-transcribe-enable-channel-identification"].lower()
            == "true"
        )
    else:
        out["enable_channel_identification"] = False
    if "x-amzn-transcribe-number-of-channels" in response.headers:
        out["number_of_channels"] = int(
            response.headers["x-amzn-transcribe-number-of-channels"]
        )
    if "x-amzn-transcribe-enable-partial-results-stabilization" in response.headers:
        out["enable_partial_results_stabilization"] = (
            response.headers[
                "x-amzn-transcribe-enable-partial-results-stabilization"
            ].lower()
            == "true"
        )
    else:
        out["enable_partial_results_stabilization"] = False
    if "x-amzn-transcribe-partial-results-stability" in response.headers:
        out["partial_results_stability"] = (
            capo_transcribe_streaming.types.partial_results_stability._deserialize_json(
                response.headers["x-amzn-transcribe-partial-results-stability"]
            )
        )
    if "x-amzn-transcribe-content-identification-type" in response.headers:
        out["content_identification_type"] = (
            capo_transcribe_streaming.types.content_identification_type._deserialize_json(
                response.headers["x-amzn-transcribe-content-identification-type"]
            )
        )
    if "x-amzn-transcribe-content-redaction-type" in response.headers:
        out["content_redaction_type"] = (
            capo_transcribe_streaming.types.content_redaction_type._deserialize_json(
                response.headers["x-amzn-transcribe-content-redaction-type"]
            )
        )
    if "x-amzn-transcribe-pii-entity-types" in response.headers:
        out["pii_entity_types"] = response.headers["x-amzn-transcribe-pii-entity-types"]
    if "x-amzn-transcribe-language-model-name" in response.headers:
        out["language_model_name"] = response.headers[
            "x-amzn-transcribe-language-model-name"
        ]
    if "x-amzn-transcribe-identify-language" in response.headers:
        out["identify_language"] = (
            response.headers["x-amzn-transcribe-identify-language"].lower() == "true"
        )
    else:
        out["identify_language"] = False
    if "x-amzn-transcribe-language-options" in response.headers:
        out["language_options"] = response.headers["x-amzn-transcribe-language-options"]
    if "x-amzn-transcribe-preferred-language" in response.headers:
        out["preferred_language"] = (
            capo_transcribe_streaming.types.language_code._deserialize_json(
                response.headers["x-amzn-transcribe-preferred-language"]
            )
        )
    if "x-amzn-transcribe-identify-multiple-languages" in response.headers:
        out["identify_multiple_languages"] = (
            response.headers["x-amzn-transcribe-identify-multiple-languages"].lower()
            == "true"
        )
    else:
        out["identify_multiple_languages"] = False
    if "x-amzn-transcribe-vocabulary-names" in response.headers:
        out["vocabulary_names"] = response.headers["x-amzn-transcribe-vocabulary-names"]
    if "x-amzn-transcribe-vocabulary-filter-names" in response.headers:
        out["vocabulary_filter_names"] = response.headers[
            "x-amzn-transcribe-vocabulary-filter-names"
        ]
    if "x-amzn-transcribe-session-resume-window" in response.headers:
        out["session_resume_window"] = int(
            response.headers["x-amzn-transcribe-session-resume-window"]
        )
    if "x-amzn-transcribe-transcript-format" in response.headers:
        out["transcript_format"] = (
            capo_transcribe_streaming.types.transcript_format._deserialize_json(
                response.headers["x-amzn-transcribe-transcript-format"]
            )
        )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_transcribe_streaming.types.start_stream_transcription_response.StartStreamTranscriptionResponse:
    _message_decoder = MessageDecoder()
    _union_deser = functools.partial(
        capo_transcribe_streaming.types.transcript_result_stream._deserialize_event_json,
        response=response,
    )
    _iter = cast(Any, response.async_iter_bytes())
    out: capo_transcribe_streaming.types.start_stream_transcription_response.StartStreamTranscriptionResponse = {
        "transcript_result_stream": cast(
            Any, async_raw_stream_to_events(_iter, _message_decoder, _union_deser)
        )
    }  # type: ignore[reportAssignmentType]
    if "x-amzn-request-id" in response.headers:
        out["request_id"] = response.headers["x-amzn-request-id"]
    if "x-amzn-transcribe-language-code" in response.headers:
        out["language_code"] = (
            capo_transcribe_streaming.types.language_code._deserialize_json(
                response.headers["x-amzn-transcribe-language-code"]
            )
        )
    if "x-amzn-transcribe-sample-rate" in response.headers:
        out["media_sample_rate_hertz"] = int(
            response.headers["x-amzn-transcribe-sample-rate"]
        )
    if "x-amzn-transcribe-media-encoding" in response.headers:
        out["media_encoding"] = (
            capo_transcribe_streaming.types.media_encoding._deserialize_json(
                response.headers["x-amzn-transcribe-media-encoding"]
            )
        )
    if "x-amzn-transcribe-vocabulary-name" in response.headers:
        out["vocabulary_name"] = response.headers["x-amzn-transcribe-vocabulary-name"]
    if "x-amzn-transcribe-session-id" in response.headers:
        out["session_id"] = response.headers["x-amzn-transcribe-session-id"]
    if "x-amzn-transcribe-vocabulary-filter-name" in response.headers:
        out["vocabulary_filter_name"] = response.headers[
            "x-amzn-transcribe-vocabulary-filter-name"
        ]
    if "x-amzn-transcribe-vocabulary-filter-method" in response.headers:
        out["vocabulary_filter_method"] = (
            capo_transcribe_streaming.types.vocabulary_filter_method._deserialize_json(
                response.headers["x-amzn-transcribe-vocabulary-filter-method"]
            )
        )
    if "x-amzn-transcribe-show-speaker-label" in response.headers:
        out["show_speaker_label"] = (
            response.headers["x-amzn-transcribe-show-speaker-label"].lower() == "true"
        )
    else:
        out["show_speaker_label"] = False
    if "x-amzn-transcribe-enable-channel-identification" in response.headers:
        out["enable_channel_identification"] = (
            response.headers["x-amzn-transcribe-enable-channel-identification"].lower()
            == "true"
        )
    else:
        out["enable_channel_identification"] = False
    if "x-amzn-transcribe-number-of-channels" in response.headers:
        out["number_of_channels"] = int(
            response.headers["x-amzn-transcribe-number-of-channels"]
        )
    if "x-amzn-transcribe-enable-partial-results-stabilization" in response.headers:
        out["enable_partial_results_stabilization"] = (
            response.headers[
                "x-amzn-transcribe-enable-partial-results-stabilization"
            ].lower()
            == "true"
        )
    else:
        out["enable_partial_results_stabilization"] = False
    if "x-amzn-transcribe-partial-results-stability" in response.headers:
        out["partial_results_stability"] = (
            capo_transcribe_streaming.types.partial_results_stability._deserialize_json(
                response.headers["x-amzn-transcribe-partial-results-stability"]
            )
        )
    if "x-amzn-transcribe-content-identification-type" in response.headers:
        out["content_identification_type"] = (
            capo_transcribe_streaming.types.content_identification_type._deserialize_json(
                response.headers["x-amzn-transcribe-content-identification-type"]
            )
        )
    if "x-amzn-transcribe-content-redaction-type" in response.headers:
        out["content_redaction_type"] = (
            capo_transcribe_streaming.types.content_redaction_type._deserialize_json(
                response.headers["x-amzn-transcribe-content-redaction-type"]
            )
        )
    if "x-amzn-transcribe-pii-entity-types" in response.headers:
        out["pii_entity_types"] = response.headers["x-amzn-transcribe-pii-entity-types"]
    if "x-amzn-transcribe-language-model-name" in response.headers:
        out["language_model_name"] = response.headers[
            "x-amzn-transcribe-language-model-name"
        ]
    if "x-amzn-transcribe-identify-language" in response.headers:
        out["identify_language"] = (
            response.headers["x-amzn-transcribe-identify-language"].lower() == "true"
        )
    else:
        out["identify_language"] = False
    if "x-amzn-transcribe-language-options" in response.headers:
        out["language_options"] = response.headers["x-amzn-transcribe-language-options"]
    if "x-amzn-transcribe-preferred-language" in response.headers:
        out["preferred_language"] = (
            capo_transcribe_streaming.types.language_code._deserialize_json(
                response.headers["x-amzn-transcribe-preferred-language"]
            )
        )
    if "x-amzn-transcribe-identify-multiple-languages" in response.headers:
        out["identify_multiple_languages"] = (
            response.headers["x-amzn-transcribe-identify-multiple-languages"].lower()
            == "true"
        )
    else:
        out["identify_multiple_languages"] = False
    if "x-amzn-transcribe-vocabulary-names" in response.headers:
        out["vocabulary_names"] = response.headers["x-amzn-transcribe-vocabulary-names"]
    if "x-amzn-transcribe-vocabulary-filter-names" in response.headers:
        out["vocabulary_filter_names"] = response.headers[
            "x-amzn-transcribe-vocabulary-filter-names"
        ]
    if "x-amzn-transcribe-session-resume-window" in response.headers:
        out["session_resume_window"] = int(
            response.headers["x-amzn-transcribe-session-resume-window"]
        )
    if "x-amzn-transcribe-transcript-format" in response.headers:
        out["transcript_format"] = (
            capo_transcribe_streaming.types.transcript_format._deserialize_json(
                response.headers["x-amzn-transcribe-transcript-format"]
            )
        )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_transcribe_streaming._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_transcribe_streaming._auth._sigv4.build_sigv4_auth_scheme(
                    "transcribe", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_transcribe_streaming._auth._signers.SigV4Signer(
                    options.credentials_provider,
                    auth_scheme=sigv4_config,
                    event_stream=True,
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_transcribe_streaming.types.start_stream_transcription_request.StartStreamTranscriptionRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_transcribe_streaming.types.content_identification_type
    import capo_transcribe_streaming.types.content_redaction_type
    import capo_transcribe_streaming.types.language_code
    import capo_transcribe_streaming.types.media_encoding
    import capo_transcribe_streaming.types.partial_results_stability
    import capo_transcribe_streaming.types.transcript_format
    import capo_transcribe_streaming.types.vocabulary_filter_method

    url = endpoint.url.rstrip("/") + "/stream-transcription"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "language_code" in input_:
        headers["x-amzn-transcribe-language-code"] = (
            capo_transcribe_streaming.types.language_code._serialize_json(
                input_["language_code"]
            )
        )
    if "media_sample_rate_hertz" in input_:
        headers["x-amzn-transcribe-sample-rate"] = str(
            input_["media_sample_rate_hertz"]
        )
    if "media_encoding" in input_:
        headers["x-amzn-transcribe-media-encoding"] = (
            capo_transcribe_streaming.types.media_encoding._serialize_json(
                input_["media_encoding"]
            )
        )
    if "vocabulary_name" in input_:
        headers["x-amzn-transcribe-vocabulary-name"] = input_["vocabulary_name"]
    if "session_id" in input_:
        headers["x-amzn-transcribe-session-id"] = input_["session_id"]
    if "vocabulary_filter_name" in input_:
        headers["x-amzn-transcribe-vocabulary-filter-name"] = input_[
            "vocabulary_filter_name"
        ]
    if "vocabulary_filter_method" in input_:
        headers["x-amzn-transcribe-vocabulary-filter-method"] = (
            capo_transcribe_streaming.types.vocabulary_filter_method._serialize_json(
                input_["vocabulary_filter_method"]
            )
        )
    if "show_speaker_label" in input_:
        headers["x-amzn-transcribe-show-speaker-label"] = (
            "true" if input_["show_speaker_label"] else "false"
        )
    if "enable_channel_identification" in input_:
        headers["x-amzn-transcribe-enable-channel-identification"] = (
            "true" if input_["enable_channel_identification"] else "false"
        )
    if "number_of_channels" in input_:
        headers["x-amzn-transcribe-number-of-channels"] = str(
            input_["number_of_channels"]
        )
    if "enable_partial_results_stabilization" in input_:
        headers["x-amzn-transcribe-enable-partial-results-stabilization"] = (
            "true" if input_["enable_partial_results_stabilization"] else "false"
        )
    if "partial_results_stability" in input_:
        headers["x-amzn-transcribe-partial-results-stability"] = (
            capo_transcribe_streaming.types.partial_results_stability._serialize_json(
                input_["partial_results_stability"]
            )
        )
    if "content_identification_type" in input_:
        headers["x-amzn-transcribe-content-identification-type"] = (
            capo_transcribe_streaming.types.content_identification_type._serialize_json(
                input_["content_identification_type"]
            )
        )
    if "content_redaction_type" in input_:
        headers["x-amzn-transcribe-content-redaction-type"] = (
            capo_transcribe_streaming.types.content_redaction_type._serialize_json(
                input_["content_redaction_type"]
            )
        )
    if "pii_entity_types" in input_:
        headers["x-amzn-transcribe-pii-entity-types"] = input_["pii_entity_types"]
    if "language_model_name" in input_:
        headers["x-amzn-transcribe-language-model-name"] = input_["language_model_name"]
    if "identify_language" in input_:
        headers["x-amzn-transcribe-identify-language"] = (
            "true" if input_["identify_language"] else "false"
        )
    if "language_options" in input_:
        headers["x-amzn-transcribe-language-options"] = input_["language_options"]
    if "preferred_language" in input_:
        headers["x-amzn-transcribe-preferred-language"] = (
            capo_transcribe_streaming.types.language_code._serialize_json(
                input_["preferred_language"]
            )
        )
    if "identify_multiple_languages" in input_:
        headers["x-amzn-transcribe-identify-multiple-languages"] = (
            "true" if input_["identify_multiple_languages"] else "false"
        )
    if "vocabulary_names" in input_:
        headers["x-amzn-transcribe-vocabulary-names"] = input_["vocabulary_names"]
    if "vocabulary_filter_names" in input_:
        headers["x-amzn-transcribe-vocabulary-filter-names"] = input_[
            "vocabulary_filter_names"
        ]
    if "session_resume_window" in input_:
        headers["x-amzn-transcribe-session-resume-window"] = str(
            input_["session_resume_window"]
        )
    if "transcript_format" in input_:
        headers["x-amzn-transcribe-transcript-format"] = (
            capo_transcribe_streaming.types.transcript_format._serialize_json(
                input_["transcript_format"]
            )
        )

    body = capo_transcribe_streaming._iter.map_sync_iterator(
        input_["audio_stream"],
        capo_transcribe_streaming.types.audio_stream._serialize_event_json,
    )

    headers["content-type"] = "application/vnd.amazon-eventstream"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url,
        "POST",
        headers=headers,
        body=body,
        context={
            "signer": signer,
            "handler_overrides": {
                "network": {
                    "http1": False,
                    "http2": True,
                    "http2_bidirectional_experimental": True,
                }
            },
        },
    )


def async_build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_transcribe_streaming.types.start_stream_transcription_request.StartStreamTranscriptionRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    import capo_transcribe_streaming.types.content_identification_type
    import capo_transcribe_streaming.types.content_redaction_type
    import capo_transcribe_streaming.types.language_code
    import capo_transcribe_streaming.types.media_encoding
    import capo_transcribe_streaming.types.partial_results_stability
    import capo_transcribe_streaming.types.transcript_format
    import capo_transcribe_streaming.types.vocabulary_filter_method

    url = endpoint.url.rstrip("/") + "/stream-transcription"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "language_code" in input_:
        headers["x-amzn-transcribe-language-code"] = (
            capo_transcribe_streaming.types.language_code._serialize_json(
                input_["language_code"]
            )
        )
    if "media_sample_rate_hertz" in input_:
        headers["x-amzn-transcribe-sample-rate"] = str(
            input_["media_sample_rate_hertz"]
        )
    if "media_encoding" in input_:
        headers["x-amzn-transcribe-media-encoding"] = (
            capo_transcribe_streaming.types.media_encoding._serialize_json(
                input_["media_encoding"]
            )
        )
    if "vocabulary_name" in input_:
        headers["x-amzn-transcribe-vocabulary-name"] = input_["vocabulary_name"]
    if "session_id" in input_:
        headers["x-amzn-transcribe-session-id"] = input_["session_id"]
    if "vocabulary_filter_name" in input_:
        headers["x-amzn-transcribe-vocabulary-filter-name"] = input_[
            "vocabulary_filter_name"
        ]
    if "vocabulary_filter_method" in input_:
        headers["x-amzn-transcribe-vocabulary-filter-method"] = (
            capo_transcribe_streaming.types.vocabulary_filter_method._serialize_json(
                input_["vocabulary_filter_method"]
            )
        )
    if "show_speaker_label" in input_:
        headers["x-amzn-transcribe-show-speaker-label"] = (
            "true" if input_["show_speaker_label"] else "false"
        )
    if "enable_channel_identification" in input_:
        headers["x-amzn-transcribe-enable-channel-identification"] = (
            "true" if input_["enable_channel_identification"] else "false"
        )
    if "number_of_channels" in input_:
        headers["x-amzn-transcribe-number-of-channels"] = str(
            input_["number_of_channels"]
        )
    if "enable_partial_results_stabilization" in input_:
        headers["x-amzn-transcribe-enable-partial-results-stabilization"] = (
            "true" if input_["enable_partial_results_stabilization"] else "false"
        )
    if "partial_results_stability" in input_:
        headers["x-amzn-transcribe-partial-results-stability"] = (
            capo_transcribe_streaming.types.partial_results_stability._serialize_json(
                input_["partial_results_stability"]
            )
        )
    if "content_identification_type" in input_:
        headers["x-amzn-transcribe-content-identification-type"] = (
            capo_transcribe_streaming.types.content_identification_type._serialize_json(
                input_["content_identification_type"]
            )
        )
    if "content_redaction_type" in input_:
        headers["x-amzn-transcribe-content-redaction-type"] = (
            capo_transcribe_streaming.types.content_redaction_type._serialize_json(
                input_["content_redaction_type"]
            )
        )
    if "pii_entity_types" in input_:
        headers["x-amzn-transcribe-pii-entity-types"] = input_["pii_entity_types"]
    if "language_model_name" in input_:
        headers["x-amzn-transcribe-language-model-name"] = input_["language_model_name"]
    if "identify_language" in input_:
        headers["x-amzn-transcribe-identify-language"] = (
            "true" if input_["identify_language"] else "false"
        )
    if "language_options" in input_:
        headers["x-amzn-transcribe-language-options"] = input_["language_options"]
    if "preferred_language" in input_:
        headers["x-amzn-transcribe-preferred-language"] = (
            capo_transcribe_streaming.types.language_code._serialize_json(
                input_["preferred_language"]
            )
        )
    if "identify_multiple_languages" in input_:
        headers["x-amzn-transcribe-identify-multiple-languages"] = (
            "true" if input_["identify_multiple_languages"] else "false"
        )
    if "vocabulary_names" in input_:
        headers["x-amzn-transcribe-vocabulary-names"] = input_["vocabulary_names"]
    if "vocabulary_filter_names" in input_:
        headers["x-amzn-transcribe-vocabulary-filter-names"] = input_[
            "vocabulary_filter_names"
        ]
    if "session_resume_window" in input_:
        headers["x-amzn-transcribe-session-resume-window"] = str(
            input_["session_resume_window"]
        )
    if "transcript_format" in input_:
        headers["x-amzn-transcribe-transcript-format"] = (
            capo_transcribe_streaming.types.transcript_format._serialize_json(
                input_["transcript_format"]
            )
        )

    body = capo_transcribe_streaming._iter.map_async_iterator(
        input_["audio_stream"],
        capo_transcribe_streaming.types.audio_stream._serialize_event_json,
    )

    headers["content-type"] = "application/vnd.amazon-eventstream"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url,
        "POST",
        headers=headers,
        body=body,
        context={
            "signer": signer,
            "handler_overrides": {
                "network": {
                    "http1": False,
                    "http2": True,
                    "http2_bidirectional_experimental": True,
                }
            },
        },
    )


def start_stream_transcription(
    options: OperationOptions,
    input_: capo_transcribe_streaming.types.start_stream_transcription_request.StartStreamTranscriptionRequest,
) -> tuple[
    capo_transcribe_streaming.types.start_stream_transcription_response.StartStreamTranscriptionResponse,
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


async def async_start_stream_transcription(
    options: AsyncOperationOptions,
    input_: capo_transcribe_streaming.types.start_stream_transcription_request.StartStreamTranscriptionRequest,
) -> tuple[
    capo_transcribe_streaming.types.start_stream_transcription_response.StartStreamTranscriptionResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(
        async_build_request(options, input_)
    )
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise
