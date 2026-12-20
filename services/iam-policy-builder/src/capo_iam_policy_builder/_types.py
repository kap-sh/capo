"""The types of a policy document, in the shape of its JSON.

The element names and what they hold come from the IAM policy grammar:
https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_grammar.html

Each type comes twice. The ``Like`` one is what ``policy_to_json`` takes, where a
single value can stand in for a list of one, as in JSON. The other one is what
``policy_from_json`` returns, where a list is always a list.
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import Literal, Union

from typing_extensions import NotRequired, ReadOnly, TypeAlias, TypedDict

Effect: TypeAlias = Literal["Allow", "Deny"]

Version: TypeAlias = Literal["2012-10-17", "2008-10-17"]

# ``IfExists`` goes with every operator but ``Null``. ``ForAllValues:`` and
# ``ForAnyValue:`` go with the string, ARN and Boolean ones.
ConditionOperator: TypeAlias = Literal[
    "StringEquals",
    "StringNotEquals",
    "StringEqualsIgnoreCase",
    "StringNotEqualsIgnoreCase",
    "StringLike",
    "StringNotLike",
    "NumericEquals",
    "NumericNotEquals",
    "NumericLessThan",
    "NumericLessThanEquals",
    "NumericGreaterThan",
    "NumericGreaterThanEquals",
    "DateEquals",
    "DateNotEquals",
    "DateLessThan",
    "DateLessThanEquals",
    "DateGreaterThan",
    "DateGreaterThanEquals",
    "ArnEquals",
    "ArnNotEquals",
    "ArnLike",
    "ArnNotLike",
    "Bool",
    "BinaryEquals",
    "IpAddress",
    "NotIpAddress",
    "Null",
    "StringEqualsIfExists",
    "StringNotEqualsIfExists",
    "StringEqualsIgnoreCaseIfExists",
    "StringNotEqualsIgnoreCaseIfExists",
    "StringLikeIfExists",
    "StringNotLikeIfExists",
    "NumericEqualsIfExists",
    "NumericNotEqualsIfExists",
    "NumericLessThanIfExists",
    "NumericLessThanEqualsIfExists",
    "NumericGreaterThanIfExists",
    "NumericGreaterThanEqualsIfExists",
    "DateEqualsIfExists",
    "DateNotEqualsIfExists",
    "DateLessThanIfExists",
    "DateLessThanEqualsIfExists",
    "DateGreaterThanIfExists",
    "DateGreaterThanEqualsIfExists",
    "ArnEqualsIfExists",
    "ArnNotEqualsIfExists",
    "ArnLikeIfExists",
    "ArnNotLikeIfExists",
    "BoolIfExists",
    "BinaryEqualsIfExists",
    "IpAddressIfExists",
    "NotIpAddressIfExists",
    "ForAllValues:StringEquals",
    "ForAllValues:StringNotEquals",
    "ForAllValues:StringEqualsIgnoreCase",
    "ForAllValues:StringNotEqualsIgnoreCase",
    "ForAllValues:StringLike",
    "ForAllValues:StringNotLike",
    "ForAllValues:ArnEquals",
    "ForAllValues:ArnNotEquals",
    "ForAllValues:ArnLike",
    "ForAllValues:ArnNotLike",
    "ForAllValues:Bool",
    "ForAllValues:StringEqualsIfExists",
    "ForAllValues:StringNotEqualsIfExists",
    "ForAllValues:StringEqualsIgnoreCaseIfExists",
    "ForAllValues:StringNotEqualsIgnoreCaseIfExists",
    "ForAllValues:StringLikeIfExists",
    "ForAllValues:StringNotLikeIfExists",
    "ForAllValues:ArnEqualsIfExists",
    "ForAllValues:ArnNotEqualsIfExists",
    "ForAllValues:ArnLikeIfExists",
    "ForAllValues:ArnNotLikeIfExists",
    "ForAllValues:BoolIfExists",
    "ForAnyValue:StringEquals",
    "ForAnyValue:StringNotEquals",
    "ForAnyValue:StringEqualsIgnoreCase",
    "ForAnyValue:StringNotEqualsIgnoreCase",
    "ForAnyValue:StringLike",
    "ForAnyValue:StringNotLike",
    "ForAnyValue:ArnEquals",
    "ForAnyValue:ArnNotEquals",
    "ForAnyValue:ArnLike",
    "ForAnyValue:ArnNotLike",
    "ForAnyValue:Bool",
    "ForAnyValue:StringEqualsIfExists",
    "ForAnyValue:StringNotEqualsIfExists",
    "ForAnyValue:StringEqualsIgnoreCaseIfExists",
    "ForAnyValue:StringNotEqualsIgnoreCaseIfExists",
    "ForAnyValue:StringLikeIfExists",
    "ForAnyValue:StringNotLikeIfExists",
    "ForAnyValue:ArnEqualsIfExists",
    "ForAnyValue:ArnNotEqualsIfExists",
    "ForAnyValue:ArnLikeIfExists",
    "ForAnyValue:ArnNotLikeIfExists",
    "ForAnyValue:BoolIfExists",
]
"""How a condition compares the request with the policy's values."""

Condition: TypeAlias = dict[ConditionOperator, dict[str, list[str]]]
"""The tests a request has to pass: operator, then condition key, then values."""

# ``list`` and not ``Sequence`` for the numbers: ``bytes`` is a ``Sequence[int]``.
ConditionLike: TypeAlias = Mapping[
    ConditionOperator,
    Mapping[
        str,
        Union[str, bool, int, float, Sequence[str], list[bool], list[int], list[float]],
    ],
]
"""A ``Condition`` as ``policy_to_json`` takes it."""


class PrincipalIds(TypedDict, total=False, closed=True):
    """Principals by kind."""

    AWS: list[str]
    """Account IDs, or ARNs of accounts, roles, users and sessions."""
    Service: list[str]
    """AWS services, such as ``lambda.amazonaws.com``."""
    Federated: list[str]
    """Identity providers: ARNs of SAML and OIDC providers, or domains."""
    CanonicalUser: list[str]
    """Accounts by their S3 canonical user IDs."""


class PrincipalIdsLike(TypedDict, total=False, closed=True):
    """``PrincipalIds`` as ``policy_to_json`` takes them."""

    AWS: ReadOnly[str | Sequence[str]]
    """Account IDs, or ARNs of accounts, roles, users and sessions."""
    Service: ReadOnly[str | Sequence[str]]
    """AWS services, such as ``lambda.amazonaws.com``."""
    Federated: ReadOnly[str | Sequence[str]]
    """Identity providers: ARNs of SAML and OIDC providers, or domains."""
    CanonicalUser: ReadOnly[str | Sequence[str]]
    """Accounts by their S3 canonical user IDs."""


Principal: TypeAlias = Union[Literal["*"], PrincipalIds]
"""Who a statement applies to; ``"*"`` is everyone."""

PrincipalLike: TypeAlias = Union[Literal["*"], PrincipalIdsLike]
"""A ``Principal`` as ``policy_to_json`` takes it."""


class Statement(TypedDict, closed=True):
    """Who may, or may not, do what to which resources."""

    Sid: NotRequired[str]
    Effect: Effect
    Principal: NotRequired[Principal]
    NotPrincipal: NotRequired[Principal]
    Action: NotRequired[list[str]]
    NotAction: NotRequired[list[str]]
    Resource: NotRequired[list[str]]
    NotResource: NotRequired[list[str]]
    Condition: NotRequired[Condition]


class StatementLike(TypedDict, closed=True):
    """A ``Statement`` as ``policy_to_json`` takes it."""

    Sid: ReadOnly[NotRequired[str]]
    Effect: ReadOnly[Effect]
    Principal: ReadOnly[NotRequired[PrincipalLike]]
    NotPrincipal: ReadOnly[NotRequired[PrincipalLike]]
    Action: ReadOnly[NotRequired[str | Sequence[str]]]
    NotAction: ReadOnly[NotRequired[str | Sequence[str]]]
    Resource: ReadOnly[NotRequired[str | Sequence[str]]]
    NotResource: ReadOnly[NotRequired[str | Sequence[str]]]
    Condition: ReadOnly[NotRequired[ConditionLike]]


class Policy(TypedDict, closed=True):
    """A policy document."""

    Version: Version
    Id: NotRequired[str]
    Statement: list[Statement]


class PolicyLike(TypedDict, closed=True):
    """A ``Policy`` as ``policy_to_json`` takes it."""

    Version: ReadOnly[Version]
    Id: ReadOnly[NotRequired[str]]
    Statement: ReadOnly[StatementLike | Sequence[StatementLike]]
