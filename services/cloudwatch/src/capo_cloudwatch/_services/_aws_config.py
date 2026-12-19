from __future__ import annotations

import configparser
import functools
import os
from dataclasses import dataclass
from pathlib import Path
from typing import TypeVar

from capo_cloudwatch._compression import DEFAULT_MIN_COMPRESSION_SIZE_BYTES
from capo_cloudwatch._services._pipeline import (
    AsyncInterceptor,
    AsyncNextFn,
    AsyncOperationRequest,
    AsyncOperationResponse,
    Interceptor,
    NextFn,
    OperationRequest,
    OperationResponse,
)

ENDPOINT_ENV_VAR = "AWS_ENDPOINT_URL_CLOUD_WATCH"
SERVICE_ID = "cloud_watch"
TInput = TypeVar("TInput")
TOutput = TypeVar("TOutput")


@dataclass(frozen=True)
class AwsSettings:
    region: str | None
    endpoint: str | None
    use_fips: bool
    use_dual_stack: bool
    max_attempts: int
    retry_mode: str
    disable_request_compression: bool
    request_min_compression_size_bytes: int


def _env_bool(name: str) -> bool | None:
    val = os.environ.get(name)
    if val is None:
        return None
    return val.strip().lower() in ("true", "1")


def _profile_bool(section: dict[str, str], key: str) -> bool | None:
    val = section.get(key)
    if val is None:
        return None
    return val.strip().lower() in ("true", "1")


def config_file() -> Path:
    raw_cfg = os.environ.get("AWS_CONFIG_FILE")
    return Path(raw_cfg).expanduser() if raw_cfg else Path.home() / ".aws" / "config"


def active_profile() -> str:
    return (
        os.environ.get("AWS_PROFILE")
        or os.environ.get("AWS_DEFAULT_PROFILE")
        or "default"
    )


def _load_profile(
    profile: str | None = None,
) -> tuple[dict[str, str], dict[str, dict[str, str]]]:
    profile = profile or active_profile()
    cfg_file = config_file()
    merged: dict[str, str] = {}
    services: dict[str, dict[str, str]] = {}
    if cfg_file.is_file():
        cfg = configparser.ConfigParser(interpolation=None)
        cfg.read(cfg_file)
        key = "default" if profile == "default" else f"profile {profile}"
        if cfg.has_section(key):
            merged.update(dict(cfg.items(key)))
        services_name = merged.get("services")
        if services_name and cfg.has_section(f"services {services_name}"):
            raw = dict(cfg.items(f"services {services_name}"))
            for svc, block in raw.items():
                parsed: dict[str, str] = {}
                for line in block.splitlines():
                    stripped = line.strip()
                    if "=" in stripped:
                        k, _, val = stripped.partition("=")
                        parsed[k.strip()] = val.strip()
                services[svc] = parsed
    return merged, services


@functools.cache
def load_aws_settings() -> AwsSettings:
    profile, services = _load_profile()
    region = os.environ.get("AWS_REGION") or profile.get("region")
    endpoint = (
        os.environ.get(ENDPOINT_ENV_VAR)
        or os.environ.get("AWS_ENDPOINT_URL")
        or services.get(SERVICE_ID, {}).get("endpoint_url")
        or profile.get("endpoint_url")
    )
    use_fips: bool | None = _env_bool("AWS_USE_FIPS_ENDPOINT")
    if use_fips is None:
        use_fips = _profile_bool(profile, "use_fips_endpoint")
    if use_fips is None:
        use_fips = False
    use_dual_stack: bool | None = _env_bool("AWS_USE_DUALSTACK_ENDPOINT")
    if use_dual_stack is None:
        use_dual_stack = _profile_bool(profile, "use_dualstack_endpoint")
    if use_dual_stack is None:
        use_dual_stack = False
    max_attempts_raw = os.environ.get("AWS_MAX_ATTEMPTS") or profile.get("max_attempts")
    max_attempts = int(max_attempts_raw) if max_attempts_raw else 3
    retry_mode = (
        (os.environ.get("AWS_RETRY_MODE") or profile.get("retry_mode") or "standard")
        .strip()
        .lower()
    )
    if retry_mode not in ("legacy", "standard", "adaptive"):
        raise ValueError(
            f"invalid retry_mode {retry_mode!r}: expected 'legacy', 'standard' or 'adaptive'"
        )
    disable_request_compression: bool | None = _env_bool(
        "AWS_DISABLE_REQUEST_COMPRESSION"
    )
    if disable_request_compression is None:
        disable_request_compression = _profile_bool(
            profile, "disable_request_compression"
        )
    if disable_request_compression is None:
        disable_request_compression = False
    min_compression_raw = os.environ.get(
        "AWS_REQUEST_MIN_COMPRESSION_SIZE_BYTES"
    ) or profile.get("request_min_compression_size_bytes")
    request_min_compression_size_bytes = (
        int(min_compression_raw)
        if min_compression_raw
        else DEFAULT_MIN_COMPRESSION_SIZE_BYTES
    )
    return AwsSettings(
        region=region,
        endpoint=endpoint,
        use_fips=use_fips,
        use_dual_stack=use_dual_stack,
        max_attempts=max_attempts,
        retry_mode=retry_mode,
        disable_request_compression=disable_request_compression,
        request_min_compression_size_bytes=request_min_compression_size_bytes,
    )


def aws_config() -> Interceptor[TInput, TOutput]:
    def interceptor(
        request: OperationRequest[TInput], next: NextFn[TInput, TOutput]
    ) -> OperationResponse[TOutput]:
        settings = load_aws_settings()
        options = request.options
        if options.region is None:
            options.region = settings.region
        if options.endpoint is None:
            options.endpoint = settings.endpoint
        if options.use_fips is None:
            options.use_fips = settings.use_fips
        if options.use_dual_stack is None:
            options.use_dual_stack = settings.use_dual_stack
        if options.retry_max_attempts is None:
            options.retry_max_attempts = settings.max_attempts
        if options.retry_mode is None:
            options.retry_mode = settings.retry_mode
        if options.disable_request_compression is None:
            options.disable_request_compression = settings.disable_request_compression
        if options.request_min_compression_size_bytes is None:
            options.request_min_compression_size_bytes = (
                settings.request_min_compression_size_bytes
            )
        return next(request)

    return interceptor


def aaws_config() -> AsyncInterceptor[TInput, TOutput]:
    async def interceptor(
        request: AsyncOperationRequest[TInput], next: AsyncNextFn[TInput, TOutput]
    ) -> AsyncOperationResponse[TOutput]:
        settings = load_aws_settings()
        options = request.options
        if options.region is None:
            options.region = settings.region
        if options.endpoint is None:
            options.endpoint = settings.endpoint
        if options.use_fips is None:
            options.use_fips = settings.use_fips
        if options.use_dual_stack is None:
            options.use_dual_stack = settings.use_dual_stack
        if options.retry_max_attempts is None:
            options.retry_max_attempts = settings.max_attempts
        if options.retry_mode is None:
            options.retry_mode = settings.retry_mode
        if options.disable_request_compression is None:
            options.disable_request_compression = settings.disable_request_compression
        if options.request_min_compression_size_bytes is None:
            options.request_min_compression_size_bytes = (
                settings.request_min_compression_size_bytes
            )
        return await next(request)

    return interceptor
