from __future__ import annotations

import json
from enum import Enum
from typing import Any, get_args
from urllib.parse import quote

from capo_iam_policy_builder import (
    ConditionOperator,
    PolicyLike,
    StatementLike,
    policy_from_json,
    policy_to_json,
)


def written(statement: StatementLike) -> dict[str, Any]:
    """The statement as it is in the policy's JSON."""
    text = policy_to_json({"Version": "2012-10-17", "Statement": [statement]})
    (result,) = json.loads(text)["Statement"]
    return result


def read(**elements: Any) -> Any:
    """The statement read from JSON with these elements and an Effect."""
    document = json.dumps({"Statement": {"Effect": "Allow", **elements}})
    (statement,) = policy_from_json(document)["Statement"]
    return statement


POLICY: PolicyLike = {
    "Version": "2012-10-17",
    "Id": "my-policy",
    "Statement": [
        {
            "Sid": "Read",
            "Effect": "Allow",
            "Principal": {"Service": ["lambda.amazonaws.com"], "AWS": ["1", "2"]},
            "Action": ["s3:GetObject", "s3:ListBucket"],
            "Resource": ["arn:aws:s3:::bucket/*"],
            "Condition": {
                "StringEquals": {"aws:SourceAccount": ["1"], "aws:SourceVpc": ["2"]},
                "ForAnyValue:StringLike": {"aws:TagKeys": ["a*", "b*"]},
            },
        },
        {
            "Effect": "Deny",
            "NotPrincipal": "*",
            "NotAction": ["iam:*"],
            "NotResource": ["*"],
        },
    ],
}


# --- writing ---


def test_writes_the_policy_as_it_is():
    assert json.loads(policy_to_json(POLICY)) == POLICY


def test_single_values_numbers_and_booleans_are_written_as_they_are():
    # IAM's grammar allows each of them without a list or quotation marks.
    statement: StatementLike = {
        "Effect": "Allow",
        "Principal": {"AWS": "1"},
        "Action": "s3:*",
        "Resource": "*",
        "Condition": {
            "Bool": {"aws:SecureTransport": True},
            "NumericLessThan": {"s3:max-keys": [10, 1.5]},
        },
    }
    assert written(statement) == statement


def test_enum_members_are_written_as_their_value():
    class Account(str, Enum):
        PROD = "123456789012"

    statement = written(
        {
            "Effect": "Allow",
            "Condition": {"StringEquals": {"aws:SourceAccount": Account.PROD}},
        }
    )
    assert statement["Condition"] == {
        "StringEquals": {"aws:SourceAccount": "123456789012"}
    }


def test_json_is_compact_unless_indented():
    policy: PolicyLike = {
        "Version": "2012-10-17",
        "Statement": [{"Effect": "Allow", "Action": ["s3:*"]}],
    }
    assert policy_to_json(policy) == (
        '{"Version":"2012-10-17","Statement":[{"Effect":"Allow","Action":["s3:*"]}]}'
    )
    assert policy_to_json(policy, indent=2).startswith(
        '{\n  "Version": "2012-10-17",\n'
    )


# --- reading ---


def test_round_trip():
    assert policy_from_json(policy_to_json(POLICY)) == POLICY


def test_reads_a_url_encoded_policy():
    policy: PolicyLike = {
        "Version": "2012-10-17",
        "Statement": [{"Effect": "Allow", "Resource": ["arn:aws:s3:::a+b/100%25/*"]}],
    }
    for text in (policy_to_json(policy), policy_to_json(policy, indent=2)):
        assert policy_from_json(quote(text, safe="")) == policy
        # Not encoded, so the percent sign in the ARN is left alone.
        assert policy_from_json(text) == policy


def test_a_missing_version_is_the_one_aws_applies():
    assert policy_from_json('{"Statement": []}')["Version"] == "2008-10-17"


def test_single_values_become_lists():
    assert read(
        Principal={"AWS": "1"},
        NotPrincipal={"Service": "x"},
        Action="a",
        NotAction="b",
        Resource="c",
        NotResource="d",
        Condition={"StringEquals": {"aws:SourceAccount": "1"}},
    ) == {
        "Effect": "Allow",
        "Principal": {"AWS": ["1"]},
        "NotPrincipal": {"Service": ["x"]},
        "Action": ["a"],
        "NotAction": ["b"],
        "Resource": ["c"],
        "NotResource": ["d"],
        "Condition": {"StringEquals": {"aws:SourceAccount": ["1"]}},
    }


def test_boolean_condition_values_become_strings():
    condition = {"Bool": {"a": True}, "Null": {"b": [False]}}
    assert read(Condition=condition)["Condition"] == {
        "Bool": {"a": ["true"]},
        "Null": {"b": ["false"]},
    }


def test_everyone_and_every_aws_account_stay_apart():
    assert read(Principal="*")["Principal"] == "*"
    assert read(Principal={"AWS": "*"})["Principal"] == {"AWS": ["*"]}


def test_unquoted_numbers_stay_as_they_were_written():
    document = """{"Statement": {
        "Effect": "Allow",
        "Principal": {"AWS": 123456789012},
        "Condition": {"NumericLessThan": {"s3:max-keys": [10, 1.50]}}
    }}"""
    (statement,) = policy_from_json(document)["Statement"]
    assert statement.get("Principal") == {"AWS": ["123456789012"]}
    assert statement.get("Condition") == {
        "NumericLessThan": {"s3:max-keys": ["10", "1.50"]}
    }


def test_empty_lists_and_objects_are_kept():
    # Without the empty list the condition would be gone, and the statement
    # would allow everyone instead of no one.
    raw = {
        "Effect": "Allow",
        "Principal": {},
        "Action": [],
        "Condition": {"StringEquals": {"aws:SourceVpc": []}, "Bool": {}},
    }
    assert read(**raw) == raw


def test_an_operator_newer_than_the_types_is_read():
    condition = {"StringMatches": {"aws:PrincipalArn": ["x"]}}
    assert read(Condition=condition)["Condition"] == condition


# --- types ---


def test_condition_operators():
    """Every operator, with the suffix and prefixes AWS allows on it."""
    kinds = ("Equals", "NotEquals")
    ranges = ("LessThan", "LessThanEquals", "GreaterThan", "GreaterThanEquals")
    qualifiable = [
        *(f"String{k}" for k in (*kinds, "Like", "NotLike")),
        *(f"String{k}IgnoreCase" for k in kinds),
        *(f"Arn{k}" for k in (*kinds, "Like", "NotLike")),
        "Bool",
    ]
    plain = [
        *qualifiable,
        *(f"{t}{k}" for t in ("Numeric", "Date") for k in (*kinds, *ranges)),
        *("BinaryEquals", "IpAddress", "NotIpAddress"),
    ]
    prefixed = [
        f"{p}:{o}" for p in ("ForAllValues", "ForAnyValue") for o in qualifiable
    ]
    expected = [f"{o}{s}" for o in (*plain, *prefixed) for s in ("", "IfExists")]
    assert sorted(get_args(ConditionOperator)) == sorted([*expected, "Null"])
