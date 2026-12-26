"""The functions AWS adds to the endpoint rules that are the same for every service."""

from __future__ import annotations

import re
from typing import Any, TypedDict


class ParsedArn(TypedDict):
    partition: str
    service: str
    region: str
    accountId: str
    resourceId: list[str]


def aws_parse_arn(arn: Any) -> ParsedArn | None:
    """AWS rules-engine ``aws.parseArn`` — split an ARN into components.

    An ARN has the shape ``arn:<partition>:<service>:<region>:<account>:<resource>``.
    Returns a :class:`ParsedArn` with ``partition``, ``service``, ``region``,
    ``accountId``, and ``resourceId`` (the trailing resource section split
    on ``:`` and ``/``). Returns ``None`` when ``arn`` is not a string, has
    fewer than six ``:``-separated parts, does not begin with ``arn``, or
    has empty ``partition``/``service``/resource sections. ``region`` and
    ``accountId`` may be empty (e.g. IAM ARNs have no region).

    Reference:
        https://smithy.io/2.0/aws/rules-engine/standard-library.html#aws-parsearn-function
    """
    if not isinstance(arn, str):
        return None
    parts = arn.split(":", 5)
    if len(parts) != 6:
        return None
    prefix, partition, service, region, account_id, resource = parts
    if prefix != "arn" or not partition or not service or not resource:
        return None
    return {
        "partition": partition,
        "service": service,
        "region": region,
        "accountId": account_id,
        "resourceId": re.split(r"[:/]", resource),
    }


_S3_BUCKET_LABEL = re.compile(r"^[a-z0-9][a-z0-9\-]{1,61}[a-z0-9]$")
_IPV4 = re.compile(r"^(\d{1,3}\.){3}\d{1,3}$")


def aws_is_virtual_hostable_s3_bucket(value: Any, allow_subdomains: Any) -> bool:
    """AWS rules-engine ``aws.isVirtualHostableS3Bucket`` — validate an S3
    bucket name for virtual-hosted-style addressing.

    Returns ``True`` when ``value`` is a DNS-compliant S3 bucket name
    (3–63 chars, lowercase alphanumeric plus hyphens, no leading/trailing
    hyphen, no IPv4-address shape). When ``allow_subdomains`` is true,
    dotted bucket names are accepted and each dot-separated label must
    independently satisfy the same rules.

    Reference:
        https://smithy.io/2.0/aws/rules-engine/standard-library.html#aws-isvirtualhostables3bucket-function
    """
    if not isinstance(value, str):
        return False
    if allow_subdomains:
        labels = value.split(".")
        return all(aws_is_virtual_hostable_s3_bucket(label, False) for label in labels)
    if _IPV4.match(value):
        return False
    return _S3_BUCKET_LABEL.match(value) is not None
